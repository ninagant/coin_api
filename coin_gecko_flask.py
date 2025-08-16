from flask import Flask, request
from flask_restx import Api, Resource, Namespace, fields
from flask_cors import CORS
import coin_gecko_service
from datetime import datetime
from flask.json.provider import JSONProvider
import json

class CustomJSONProvider(JSONProvider):
    def dumps(self, obj, **kwargs):
        return json.dumps(obj, default=self.default, **kwargs)
    
    def loads(self, s, **kwargs):
        return json.loads(s, **kwargs)
    
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

app = Flask(__name__)
app.json = CustomJSONProvider(app)
CORS(app)  # Enable CORS for all routes

# Configure Swagger UI to work with CORS
api = Api(app, version='1.0', 
          title='CoinGecko API',
          description='A simple CoinGecko API wrapper',
          doc='/swagger/',  # Specify a custom URL for Swagger UI
          prefix='/api')

# Create a namespace
ns = Namespace('coins', description='Cryptocurrency operations')

# Define models for Swagger documentation
coin_model = api.model('Coin', {
    'name': fields.String(description='Cryptocurrency name'),
    'symbol': fields.String(description='Cryptocurrency symbol'),
    'price': fields.String(description='Current price')
})

coin_list_model = api.model('CoinList', {
    'coins': fields.List(fields.Nested(coin_model))
})

api.add_namespace(ns)

@ns.route('/')
class CoinList(Resource):
    @ns.doc('list_coins')
    @ns.response(200, 'Success', coin_list_model)
    @ns.response(500, 'Internal Server Error')
    def get(self):
        """List all cryptocurrency data"""
        try:
            data = coin_gecko_service.service_layer().get_all_elements()
            if data is None:
                return {'error': 'Database error occurred'}, 500
            
            formatted_data = []
            for row in data:
                formatted_data.append({
                    'name': row[1],
                    'symbol': row[2],
                    'price': row[3] if row[3] is not None else None
                })
            return {'coins': formatted_data}
        except Exception as e:
            return {'error': str(e)}, 500

@ns.route('/price')
class CoinPrice(Resource):
    @ns.doc('get_coin_price')
    @ns.param('name', 'The cryptocurrency name (symbol or full name)', _in='query', required=True)
    @ns.response(200, 'Success', coin_model)
    @ns.response(400, 'Invalid request')
    @ns.response(404, 'Cryptocurrency not found')
    @ns.response(500, 'Internal Server Error')
    def get(self):
        """Get price for a specific cryptocurrency"""
        name = request.args.get('name')
        if not name:
            return {'error': 'Name parameter is required'}, 400
        
        try:
            result = coin_gecko_service.service_layer().get_price_by_name(name)
            if result is None:
                return {'error': 'Cryptocurrency not found'}, 404
            
            return {
                'name': result[0],
                'symbol': result[1],
                'price': result[2] if result[2] is not None else None
            }
        except Exception as e:
            return {'error': str(e)}, 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Using port 5001 to avoid conflicts with AirPlay
import os
import json
import oracledb
from datetime import datetime, date
from dotenv import load_dotenv

class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return json.JSONEncoder.default(self, obj)

# Configure thin mode with wallet
wallet_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'wallet'))
os.environ['TNS_ADMIN'] = wallet_path

# Set configuration directory
oracledb.defaults.config_dir = wallet_path

# Enable thin mode
oracledb.thin = True

# Load environment variables
load_dotenv()

class OracleSalesServer:
    def __init__(self):
        self.user = os.getenv('ORACLE_USER')
        self.password = os.getenv('ORACLE_PASSWORD')
        self.dsn = os.getenv('ORACLE_DSN')
        self.wallet_password = os.getenv('WALLET_PASSWORD')
        self.connection = None

    def connect(self):
        """Establish connection to Oracle database"""
        try:
            # Debug info before connection attempt
            print(json.dumps({
                "debug": {
                    "user": self.user.upper(),
                    "tns_admin": os.environ.get('TNS_ADMIN'),
                    "wallet_files": os.listdir(oracledb.defaults.config_dir)
                }
            }))
            
            # Use TNS alias from tnsnames.ora
            # Try connecting with SSL configuration
            self.connection = oracledb.connect(
                user=self.user.upper(),
                password=self.password,
                dsn="ea23aidb_high",
                config_dir=wallet_path,
                wallet_location=wallet_path,
                wallet_password=self.wallet_password
            )
        except oracledb.Error as e:
            print(json.dumps({
                "debug": {
                    "user": self.user.upper(),
                    "tns_admin": os.environ.get('TNS_ADMIN'),
                    "error": str(e)
                }
            }))
            raise

    def disconnect(self):
        """Close the database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None

    def get_sales_by_region(self, region):
        """Get sales data for a specific region"""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT *
            FROM ADMIN.SALES
            WHERE region = :region
        """, region=region)
        
        columns = [col[0].lower() for col in cursor.description]
        results = []
        
        for row in cursor:
            results.append(dict(zip(columns, row)))
        
        cursor.close()
        return results

    def get_total_sales(self, region=None):
        """Get total sales amount, optionally filtered by region"""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        if region:
            cursor.execute("""
                SELECT NVL(SUM(amount), 0) as total
                FROM ADMIN.SALES
                WHERE region = :region
            """, region=region)
        else:
            cursor.execute("""
                SELECT NVL(SUM(amount), 0) as total
                FROM ADMIN.SALES
            """)
        
        result = cursor.fetchone()[0]
        cursor.close()
        return float(result)

def handle_request(request):
    """Handle incoming MCP requests"""
    server = OracleSalesServer()
    
    try:
        request_data = json.loads(request)
        command = request_data.get('command', '')
        params = request_data.get('parameters', {})
        
        if command == 'get_sales':
            region = params.get('region')
            if not region:
                return json.dumps({
                    'error': 'Region parameter is required'
                })
            
            results = server.get_sales_by_region(region)
            return json.dumps({
                'sales': results
            }, cls=DateTimeEncoder)
            
        elif command == 'get_total':
            region = params.get('region')
            total = server.get_total_sales(region)
            return json.dumps({
                'total': total
            }, cls=DateTimeEncoder)
            
        else:
            return json.dumps({
                'error': f'Unknown command: {command}'
            })
            
    except Exception as e:
        return json.dumps({
            'error': str(e)
        })
    finally:
        server.disconnect()

def main():
    """Main loop to handle stdin/stdout communication"""
    while True:
        try:
            request = input()
            response = handle_request(request)
            print(response)
        except EOFError:
            break
        except Exception as e:
            print(json.dumps({'error': str(e)}))

if __name__ == '__main__':
    main()

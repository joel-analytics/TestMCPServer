import json
from server import handle_request

# Test get_sales for North West region
test_request1 = {
    "command": "get_sales",
    "parameters": {
        "region": "North West"
    }
}
print("\nTesting get_sales for North West region:")
print(handle_request(json.dumps(test_request1)))

# Test get_total for North East region
test_request2 = {
    "command": "get_total",
    "parameters": {
        "region": "North East"
    }
}
print("\nTesting get_total for North East region:")
print(handle_request(json.dumps(test_request2)))

# Test get_total for all regions
test_request3 = {
    "command": "get_total",
    "parameters": {}
}
print("\nTesting get_total for all regions:")
print(handle_request(json.dumps(test_request3)))

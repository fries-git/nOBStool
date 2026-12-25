from . import connection
import asyncio
import json
import uuid

async def request(request_type, request_data=None):
    await connection.ws.send(json.dumps({"op": 6,"d": {"requestType": request_type,"requestId": str(uuid.uuid4()),"requestData": request_data or {}}}))
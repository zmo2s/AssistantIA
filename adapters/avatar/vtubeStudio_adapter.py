import websockets
from dotenv import load_dotenv

PLUGIN_NAME = "CustomLipsyncPlugin"
# "WavLipSync"
PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()
from elevenlabs.client import ElevenLabs
import os
from dotenv import load_dotenv


PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()
import json
import uuid

import io

class VtubeStudioAdapter():
    def __init__(self):
        pass
    async def sendVolume(self, websocket, volume):
        # Clamp the volume to the 0.0 - 1.0 range
        volume = max(0.0, min(1.0, volume))

        payload = {
            "apiName": "VTubeStudioPublicAPI",
            "apiVersion": "1.0",
            "requestID": str(uuid.uuid4()),
            "messageType": "InjectParameterDataRequest",
            "data": {
                "parameterValues": [
                    {
                        "id": "MouthOpen",  # Send to the correct parameter
                        "value": volume
                    }
                ]
            }
        }

        # Send the payload over the WebSocket connection
        await websocket.send(json.dumps(payload))



    def load_token(self):
        if os.path.exists(TOKEN_FILE):
            with open(TOKEN_FILE, "r") as f:
                return json.load(f).get("token")
        return None

    def save_token(self,token):
        with open(TOKEN_FILE, "w") as f:
            json.dump({"token": token}, f)

    async def authenticate(self,websocket):
        # Try with stored token
        token =  self.load_token()
        if token:
            await websocket.send(json.dumps({
                "apiName": "VTubeStudioPublicAPI",
                "apiVersion": "1.0",
                "requestID": str(uuid.uuid4()),
                "messageType": "AuthenticationRequest",
                "data": {
                    "pluginName": PLUGIN_NAME,
                    "pluginDeveloper": PLUGIN_DEV,
                    "authenticationToken": token
                }
            }))
            auth_response = json.loads(await websocket.recv())
            if auth_response["data"]["authenticated"]:
                print("🔑 Authenticated with stored token.")
                return True
            else:
                print("⚠️ Stored token invalid, requesting new one...")

        # Request new token if needed
        await websocket.send(json.dumps({
            "apiName": "VTubeStudioPublicAPI",
            "apiVersion": "1.0",
            "requestID": str(uuid.uuid4()),
            "messageType": "AuthenticationTokenRequest",
            "data": {
                "pluginName": PLUGIN_NAME,
                "pluginDeveloper": PLUGIN_DEV
            }
        }))
        token_response = json.loads(await websocket.recv())
        new_token = token_response["data"]["authenticationToken"]
        self.save_token(new_token)
        print("💾 New token saved.")

        # Authenticate with new token
        await websocket.send(json.dumps({
            "apiName": "VTubeStudioPublicAPI",
            "apiVersion": "1.0",
            "requestID": str(uuid.uuid4()),
            "messageType": "AuthenticationRequest",
            "data": {
                "pluginName": PLUGIN_NAME,
                "pluginDeveloper": PLUGIN_DEV,
                "authenticationToken": new_token
            }
        }))
        auth_response = json.loads(await websocket.recv())
        return auth_response["data"]["authenticated"]
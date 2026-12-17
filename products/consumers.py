import json
from channels.generic.websocket import AsyncJsonWebsocketConsumer

class ChatConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        print("Hello Websocket")
        await self.accept()


    async def disconnect(self, close_code):
        print("Websocket Disconnection")


    async def receive(self,text_data):
        data = json.loads(text_data)
        print("Websocket Receive")

        message= data['message']

        await self.send(text_data=json.dumps({
            "message":message
        }))
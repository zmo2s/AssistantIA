# async def apiAudio(reply):
#     response = requests.get(
#         "http://localhost:8000/speak",
#         params={"text": reply, "anime": False}
#     )
#
#     # Lire l'audio si la réponse est OK
#     if response.status_code == 200:
#         wav_stream = io.BytesIO(response.content)
#
#         try:
#             async with websockets.connect(uri) as websocket:
#                 if await EvenLabsAdapter.authenticate(websocket):
#                     print("✅ Connecté à VTube Studio")
#                     await play_wav_and_sync(websocket, wav_stream)
#                 else:
#                     print("❌ Authentification échouée.")
#         except websockets.exceptions.ConnectionClosed as e:
#             print(f"❌ WebSocket fermé : {e}")
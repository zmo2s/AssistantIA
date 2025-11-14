from abc import ABC, abstractmethod

class NLPPort(ABC):
    @abstractmethod
    def ask(self, message) -> str:
        pass


class Avatar():
    @abstractmethod
    def sendVolume(self,websocket, volume):
        pass

    @abstractmethod
    def authenticate(self, websocket, volume):
        pass




class TTS():
    @abstractmethod
    def sendVolume(self,websocket, volume):
        pass
    def synthesize(self):
        pass


class EvenLabsPort():
    @abstractmethod

    def evenlabs(self,str):
        pass



class LipSyncAdapter():
    @abstractmethod
    def play_wav_and_sync(self,websocket):
        pass
    def VoiceListener(self):
        pass

    def play(self):
        pass

class VoiceListenerPort():
    @abstractmethod
    def VoiceListener(self):
        pass










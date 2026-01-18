import asyncio
import pyaudio
from pydub import AudioSegment
import os
import io
class AudioOutput:
    @staticmethod
    async def play(wav_source: io.BytesIO, device_name: str = "Voicemeeter Input"):
        """
        Plays an in-memory WAV (BytesIO) through:
        🎙 Voicemeeter Input
        🎧 SteelSeries Sonar - Microphone
        🔊 Headphones
        """
        if not isinstance(wav_source, io.BytesIO):
            raise TypeError("❌ wav_source must be a BytesIO object")

        p = pyaudio.PyAudio()

        # 🔎 Find device by partial name
        def find_device_by_name(name_part):
            for i in range(p.get_device_count()):
                dev = p.get_device_info_by_index(i)
                if name_part.lower() in dev["name"].lower() and dev["maxOutputChannels"] > 0:
                    print(f"🎯 Using device: {dev['name']} (index={i})")
                    return i
            raise RuntimeError(f"❌ No device with '{name_part}' found")

        # 🎯 Device selection
        vm_index = find_device_by_name("Voicemeeter Input")
        sonar_index = find_device_by_name("SteelSeries Sonar - Microphone")
        headphones_index = find_device_by_name("Haut-parleurs")  # Adjust name if needed

        # 🎵 Load WAV from BytesIO
        wav_source.seek(0)
        wav = AudioSegment.from_file(wav_source).set_channels(1)  # mono
        raw_bytes = wav.raw_data

        # ▶️ Play synchronously in background
        def _play_sync():
            print("🎧 Playing on Voicemeeter + Sonar + Headphones...")

            stream_vm = p.open(format=p.get_format_from_width(wav.sample_width),
                               channels=1, rate=wav.frame_rate,
                               output=True, output_device_index=vm_index)

            stream_sonar = p.open(format=p.get_format_from_width(wav.sample_width),
                                  channels=1, rate=wav.frame_rate,
                                  output=True, output_device_index=sonar_index)

            stream_hp = p.open(format=p.get_format_from_width(wav.sample_width),
                               channels=1, rate=wav.frame_rate,
                               output=True, output_device_index=headphones_index)

            chunk_size = 1024
            for i in range(0, len(raw_bytes), chunk_size):
                frame = raw_bytes[i:i + chunk_size]
                stream_vm.write(frame)
                stream_sonar.write(frame)
                stream_hp.write(frame)

            stream_vm.close()
            stream_sonar.close()
            stream_hp.close()

        await asyncio.to_thread(_play_sync)
        p.terminate()

        print("✨ Finished playing on all devices!")

    async def play1(wav_source= "C:\\Users\\anto9\\PycharmProjects\\pythonProject3\\output.wav", device_name: str = "Voicemeeter Input"):
        """
        Plays a WAV file or in-memory BytesIO through:
        🎙 Voicemeeter Input (virtual mic)
        🎧 SteelSeries Sonar - Microphone
        🔊 Headphones / Speakers (real audio output)
        """

        p = pyaudio.PyAudio()

        print("\n🔍 AVAILABLE AUDIO DEVICES:\n")
        for i in range(p.get_device_count()):
            dev = p.get_device_info_by_index(i)
            print(f"🔢 Index: {i}")
            print(f"📌 Name: {dev['name']}")
            print(f"🎚️ Max Input Channels: {dev['maxInputChannels']}")
            print(f"🔊 Max Output Channels: {dev['maxOutputChannels']}")
            print("-" * 50)

        # 1️⃣ Secure device lookup
        def find_device_by_name(name_part):
            for i in range(p.get_device_count()):
                dev = p.get_device_info_by_index(i)
                if name_part.lower() in dev["name"].lower() and dev["maxOutputChannels"] > 0:
                    print(f"🎯 Using device: {dev['name']} (index={i})")
                    return i
            raise RuntimeError(f"❌ No device found containing: {name_part}")

        # 2️⃣ Find all output devices
        vm_index = find_device_by_name("Voicemeeter Input")
        sonar_index = find_device_by_name("SteelSeries Sonar - Microphone")
        headphones_index = find_device_by_name("Haut-parleurs (Realtek(R) Audio")  # CHANGE if needed

        # 3️⃣ Handle WAV source — supports path OR BytesIO
        if isinstance(wav_source, io.BytesIO):
            print("📄 Using in-memory BytesIO audio")
            wav_source.seek(0)
            wav = AudioSegment.from_file(wav_source).set_channels(1)
        else:
            if not os.path.exists(wav_source):
                raise FileNotFoundError(f"❌ File not found: {wav_source}")
            print("📁 Loading WAV from file")
            wav = AudioSegment.from_wav(wav_source).set_channels(1)

        raw_bytes = wav.raw_data

        # 4️⃣ Playback in background thread — sync to 3 devices
        def _play_sync():
            print("🎧 Playing on Voicemeeter + Sonar + Headphones...")

            stream_vm = p.open(format=p.get_format_from_width(wav.sample_width),
                               channels=1, rate=wav.frame_rate,
                               output=True, output_device_index=vm_index)

            stream_sonar = p.open(format=p.get_format_from_width(wav.sample_width),
                                  channels=1, rate=wav.frame_rate,
                                  output=True, output_device_index=sonar_index)

            stream_hp = p.open(format=p.get_format_from_width(wav.sample_width),
                               channels=1, rate=wav.frame_rate,
                               output=True, output_device_index=headphones_index)

            chunk_size = 1024
            for i in range(0, len(raw_bytes), chunk_size):
                frame = raw_bytes[i:i + chunk_size]
                stream_vm.write(frame)
                stream_sonar.write(frame)
                stream_hp.write(frame)

            # Cleanup
            stream_vm.stop_stream(); stream_vm.close()
            stream_sonar.stop_stream(); stream_sonar.close()
            stream_hp.stop_stream(); stream_hp.close()

        await asyncio.to_thread(_play_sync)
        p.terminate()

        print("✨ Finished playing on all devices!")


# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    # Full path to your WAV file
    wav_file = r"C:\Users\anto9\PycharmProjects\pythonProject3\output.wav"
    asyncio.run(AudioOutput.play(wav_file))

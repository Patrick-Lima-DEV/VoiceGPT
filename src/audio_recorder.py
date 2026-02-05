"""
Módulo para gravação de áudio do microfone
"""
import pyaudio
import wave
import os
from datetime import datetime
from config.settings import AUDIO_DIR, AUDIO_FORMAT, AUDIO_SAMPLE_RATE, AUDIO_CHANNELS, AUDIO_CHUNK_SIZE


class AudioRecorder:
    """Classe para gerenciar gravação de áudio"""
    
    def __init__(self):
        self.format = pyaudio.paFloat32
        self.channels = AUDIO_CHANNELS
        self.sample_rate = AUDIO_SAMPLE_RATE
        self.chunk_size = AUDIO_CHUNK_SIZE
        self.audio = pyaudio.PyAudio()
        
    def record_audio(self, duration=10, filename=None):
        """
        Grava áudio do microfone
        
        Args:
            duration (int): Duração da gravação em segundos
            filename (str): Nome do arquivo (opcional)
        
        Returns:
            str: Caminho do arquivo gravado
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audio_{timestamp}.{AUDIO_FORMAT}"
        
        filepath = os.path.join(AUDIO_DIR, filename)
        
        print(f"🎤 Iniciando gravação de {duration} segundos...")
        print("Fale agora...")
        
        try:
            stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            
            frames = []
            for i in range(0, int(self.sample_rate / self.chunk_size * duration)):
                data = stream.read(self.chunk_size)
                frames.append(data)
            
            stream.stop_stream()
            stream.close()
            
            # Salva o arquivo de áudio
            with wave.open(filepath, 'wb') as wav_file:
                wav_file.setnchannels(self.channels)
                wav_file.setsampwidth(self.audio.get_sample_size(self.format))
                wav_file.setframerate(self.sample_rate)
                wav_file.writeframes(b''.join(frames))
            
            print(f"✅ Áudio gravado com sucesso: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Erro ao gravar áudio: {e}")
            return None
    
    def close(self):
        """Fecha o objeto PyAudio"""
        self.audio.terminate()

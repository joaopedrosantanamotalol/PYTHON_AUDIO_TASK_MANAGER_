import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel
import json
from pathlib import Path
from functions.text_functions.normalize_function import Normalizar
from find_open_apps.app_open import AbrirApp
# ----------------------------
# Aplicativos conhecidos
# ----------------------------

BASE_DIR = Path(__file__).resolve().parent

catalogo_path = BASE_DIR / "recog_audios" / "catalogo_apps.json"
aliases_path = BASE_DIR / "recog_audios" / "aliases.json"

with open(catalogo_path, "r", encoding="utf-8") as f:
    catalogo = json.load(f)

with open(aliases_path, "r", encoding="utf-8") as f:
    aliases = json.load(f)

abridor = AbrirApp(
    catalogo,
    aliases
)
print(f"Aplicativos carregados: {len(catalogo)}")
# ----------------------------
# Configuração de áudio
# ----------------------------

fs = 48000
seconds = 3

# ----------------------------
# Carrega o Whisper
# ----------------------------

print("Carregando modelo...")

model = WhisperModel(
    "Systran/faster-whisper-base",
    device="cpu",
    compute_type="int8"
)

# ----------------------------
# Grava áudio
# ----------------------------

print("Fale agora...")

audio = sd.rec(
    int(seconds * fs),
    samplerate=fs,
    channels=1,
    dtype="int16"
)

sd.wait()

write("teste.wav", fs, audio)

print("Transcrevendo...")

# ----------------------------
# Transcrição
# ----------------------------

segments, info = model.transcribe(
    "teste.wav",
    language="pt",
)

texto = " ".join(segment.text for segment in segments)
texto = texto.lower().strip()
texto = Normalizar.normalizar_texto(texto)

print("\nTexto reconhecido:")
print(texto)

# ----------------------------
# Executa comando
# ----------------------------

if texto.startswith("oi"):

    app = texto.replace("oi", "", 1).strip()

    print(f"Comando solicitado: {app}")

    if abridor.abrir_app(app):
        print("Nome recebido:", app)
        print(f"\nAbrindo {app}...")

    else:
        print(f"\nNão encontrei nenhum executável para '{app}'")

else:
    print("\nNenhum comando reconhecido.")
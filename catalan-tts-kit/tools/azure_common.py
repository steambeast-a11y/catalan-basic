"""Shared Azure AI Speech helpers: credentials, retrying HTTP, one-line synthesis."""
import html, os, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMAT = 'audio-24khz-48kbitrate-mono-mp3'


def load_env():
    """AZURE_SPEECH_KEY / AZURE_SPEECH_REGION from the environment, else the first of $ENV_FILE, ./.env, <kit>/.env."""
    env = dict(os.environ)
    for c in (os.environ.get('ENV_FILE'), '.env', ROOT / '.env'):
        if c and Path(c).is_file():
            for line in Path(c).read_text(encoding='utf-8').splitlines():
                if line.strip() and not line.lstrip().startswith('#') and '=' in line:
                    k, v = line.split('=', 1)
                    env.setdefault(k.strip(), v.strip().strip('"\''))
            break
    key, region = env.get('AZURE_SPEECH_KEY'), env.get('AZURE_SPEECH_REGION')
    if not key or not region:
        sys.exit('Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION (environment or .env).')
    return key, region


def request(url, key, data=None, headers=None):
    h = {'Ocp-Apim-Subscription-Key': key, 'User-Agent': 'catalan-tts-kit'}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h, method='POST' if data is not None else 'GET')
    for attempt in range(6):             # the free tier throttles bursts (HTTP 429): wait and retry
        try:
            return urllib.request.urlopen(req, timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 5:
                time.sleep(float(e.headers.get('Retry-After') or 0) or 5 * (attempt + 1))
                continue
            raise RuntimeError(f'HTTP {e.code} {e.read()[:200]!r}') from None


def speak(key, region, voice, text, rate=None, ipa=None):
    """One voice, one line -> MP3 bytes. The SSML language is the voice's own locale (e.g. ca-ES)."""
    inner = html.escape(text)
    if ipa:                              # force the pronunciation, e.g. ge -> ˈʒe
        inner = f'<phoneme alphabet="ipa" ph="{html.escape(ipa, quote=True)}">{inner}</phoneme>'
    if rate:
        inner = f'<prosody rate="{rate}">{inner}</prosody>'
    lang = '-'.join(voice.split('-')[:2])
    ssml = (f'<speak version="1.0" xml:lang="{lang}" xmlns="http://www.w3.org/2001/10/synthesis">'
            f'<voice name="{voice}">{inner}</voice></speak>')
    time.sleep(1.5)                      # stay under the free tier's request rate
    return request(f'https://{region}.tts.speech.microsoft.com/cognitiveservices/v1', key, ssml.encode('utf-8'),
                   {'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': FORMAT})

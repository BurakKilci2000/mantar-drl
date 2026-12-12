# mantar-drl kapsayıcı görüntüsü (12. hafta)
# Derleme:  docker compose build
# Görüntü yalnız işlemciyle (CPU) çalışır; raporun bütün sonuçları da CPU'da üretildi.
FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    MPLBACKEND=Agg \
    MANTAR_DEVICE=cpu \
    MANTAR_RUNS_DIR=/uygulama/runs

WORKDIR /uygulama

# 1) PyTorch'un CPU sürümü: PyPI'deki Linux paketi CUDA kitaplıklarıyla birlikte ≈2,5 GB indirir,
#    CPU paketi bunun yaklaşık onda biridir. torch'un bağımlılıkları (typing-extensions vb.)
#    PyPI'den gelir; PyTorch dizinindeki kopyaların bir kısmı pip'in yeni sürümleriyle kurulamıyor.
RUN pip install "torch==2.3.1+cpu" \
        --index-url https://download.pytorch.org/whl/cpu \
        --extra-index-url https://pypi.org/simple

# 2) Diğer bağımlılıklar (torch zaten kurulu olduğu için yeniden indirilmez)
COPY 04_Kurulum/requirements.txt 04_Kurulum/requirements.txt
RUN pip install -r 04_Kurulum/requirements.txt

# 3) Kaynak kod (runs/, .venv/ ve .git/ .dockerignore ile dışarıda bırakılır)
COPY . .

# Kök olmayan kullanıcı; runs/ klasörü bağlanan birimle değiştirilir
RUN useradd --create-home --uid 1000 mantar && mkdir -p runs && chown -R mantar:mantar /uygulama
USER mantar

EXPOSE 8501
# browser.serverAddress: terminalde tarayıcıya yazılacak adres olarak localhost görünsün
CMD ["streamlit", "run", "arayuz/uygulama.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true", \
     "--browser.serverAddress=localhost", "--browser.gatherUsageStats=false"]

import streamlit as st
import pandas as pd
import subprocess
import os
import glob
import platform
import shutil
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Smart Chart AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme support
st.markdown("""
<style>
    .main {
        background-color: #0E1117;
    }
    .stApp {
        background-color: #0E1117;
    }
    h1, h2, h3 {
        color: #FAFAFA;
    }
    .stMarkdown {
        color: #FAFAFA;
    }
    .uploadedFile {
        background-color: #262730;
    }
    .stButton>button {
        background-color: #1F77B4;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1565A0;
    }
</style>
""", unsafe_allow_html=True)

# API Key input
api_key = os.getenv("GOOGLE_API_KEY", "").strip()

# Check for placeholder values or empty strings
if api_key == "YOUR_API_KEY_HERE" or api_key == "":
    api_key = None

st.sidebar.title("⚙️ Yapılandırma")
st.sidebar.markdown("---")

# Use session state to handle key updates
if 'gemini_api_key' not in st.session_state:
    st.session_state.gemini_api_key = api_key

# Input field that defaults to env var but allows change
user_api_key = st.sidebar.text_input(
    "Google Gemini API Anahtarı",
    value=st.session_state.gemini_api_key if st.session_state.gemini_api_key else "",
    type="password",
    help="Google Gemini API anahtarınızı girin",
    key="api_key_input"
)

# Use the input value
final_api_key = user_api_key.strip()
if final_api_key:
    api_key = final_api_key

# Validation feedback
if api_key:
    if not api_key.startswith("AIza"):
        st.sidebar.warning("⚠️ API anahtarı 'AIza' ile başlamalıdır. Anahtarınızı kontrol edin.")
    else:
        st.sidebar.success("✅ API anahtarı hazır")
else:
    st.sidebar.error("❌ API anahtarı eksik")

# Allow easy access to get a key
if not api_key:
    st.sidebar.markdown("[Google AI Studio'dan Anahtar Al](https://aistudio.google.com/app/apikey)")

st.sidebar.markdown("---")

# Helper function to find Rscript
def find_rscript():
    """Find Rscript executable in common locations"""
    # First try direct command (if in PATH)
    rscript_cmd = shutil.which("Rscript")
    if rscript_cmd:
        return rscript_cmd
    
    # Windows common locations - try more specific paths
    if platform.system() == "Windows":
        # Try to find R installation directories
        possible_base_paths = [
            r"C:\Program Files\R",
            r"C:\Program Files (x86)\R",
            os.path.expanduser(r"~\AppData\Local\Programs\R"),
            r"D:\Program Files\R",
            r"D:\R",
            r"D:\\",
        ]
        
        for base_path in possible_base_paths:
            if os.path.exists(base_path):
                # Look for R-x.x.x directories
                try:
                    r_dirs = [d for d in os.listdir(base_path) if d.startswith("R-") and os.path.isdir(os.path.join(base_path, d))]
                    if r_dirs:
                        # Sort to get latest version
                        r_dirs.sort(reverse=True)
                        latest_r_dir = r_dirs[0]
                        rscript_path = os.path.join(base_path, latest_r_dir, "bin", "Rscript.exe")
                        if os.path.exists(rscript_path):
                            return rscript_path
                except (OSError, PermissionError):
                    continue
        
        # Also try glob pattern as fallback
        common_patterns = [
            r"C:\Program Files\R\R-*\bin\Rscript.exe",
            r"C:\Program Files (x86)\R\R-*\bin\Rscript.exe",
            r"D:\Program Files\R\R-*\bin\Rscript.exe",
            r"D:\R\R-*\bin\Rscript.exe",
            r"D:\R-*\bin\Rscript.exe",
        ]
        for pattern in common_patterns:
            matches = glob.glob(pattern)
            if matches:
                matches.sort(reverse=True)
                if os.path.exists(matches[0]):
                    return matches[0]
    
    return None

# Try to find Rscript and allow manual override
if 'rscript_path' not in st.session_state:
    st.session_state.rscript_path = find_rscript()

# Allow manual R path input
manual_r_path = st.sidebar.text_input(
    "Rscript Yolu (Manuel - Opsiyonel)",
    value=st.session_state.get('manual_r_path', ''),
    help="Rscript.exe'nin tam yolunu girin (örn: C:\\Program Files\\R\\R-4.3.0\\bin\\Rscript.exe)",
    placeholder="C:\\Program Files\\R\\R-4.x.x\\bin\\Rscript.exe"
)

# Update session state
if manual_r_path:
    st.session_state.manual_r_path = manual_r_path
    if os.path.exists(manual_r_path):
        st.session_state.rscript_path = manual_r_path
        st.sidebar.success(f"✅ Manuel yol kullanılıyor: {manual_r_path}")
    else:
        st.sidebar.warning(f"⚠️ Belirtilen yol bulunamadı: {manual_r_path}")
elif st.session_state.rscript_path:
    st.sidebar.success(f"✅ R bulundu: {st.session_state.rscript_path}")
else:
    st.sidebar.warning("⚠️ R bulunamadı. CSV analizi çalışmayabilir.")

st.sidebar.markdown("---")
st.sidebar.info("""
**Smart Chart AI** şunları birleştirir:
- 🐍 Python (Streamlit)
- 📈 R (ggplot2)
- 🤖 Google Gemini 1.5 Flash
""")

# Main title
st.title("📊 Smart Chart AI")
st.markdown("**Otomatik Analiz & Grafik Dedektifi Paneli**")

# Create tabs
tab1, tab2 = st.tabs(["🔍 Otomatik Analiz", "🕵️ Grafik Dedektifi"])

# ============================================================================
# TAB 1: AUTO-ANALYSIS
# ============================================================================
with tab1:
    st.header("🔍 Otomatik Analiz")
    st.markdown("R (ggplot2) kullanarak 10 farklı grafik türü otomatik oluşturmak için bir CSV dosyası yükleyin")
    
    uploaded_file = st.file_uploader(
        "Bir CSV dosyası seçin",
        type=['csv'],
        help="Görselleştirmeler oluşturmak için veri dosyanızı yükleyin"
    )
    
    if uploaded_file is not None:
        # Display file info
        df = pd.read_csv(uploaded_file)
        st.success(f"✅ Dosya yüklendi: {uploaded_file.name} ({len(df)} satır, {len(df.columns)} sütun)")
        
        # Show data preview
        with st.expander("📋 Veri Önizleme", expanded=False):
            st.dataframe(df.head(10))
            st.caption(f"Boyut: {df.shape[0]} satır × {df.shape[1]} sütun")
        
        # Analyze button
        if st.button("🚀 R ile Analiz Et", type="primary", use_container_width=True):
            try:
                # Save uploaded file temporarily
                temp_filename = f"temp_{uploaded_file.name}"
                with open(temp_filename, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Create plots directory if it doesn't exist
                if not os.path.exists("plots"):
                    os.makedirs("plots")
                
                # Clear existing plots
                for file in glob.glob("plots/*.png"):
                    os.remove(file)
                
                # Find Rscript (use session state value if available, otherwise search again)
                rscript_cmd = st.session_state.get('rscript_path') or find_rscript()
                
                if not rscript_cmd:
                    st.error("❌ Rscript bulunamadı.")
                    
                    # Show debug information
                    with st.expander("🔍 Debug Bilgisi", expanded=False):
                        st.write("**Kontrol edilen konumlar:**")
                        checked_paths = [
                            r"C:\Program Files\R",
                            r"C:\Program Files (x86)\R",
                            os.path.expanduser(r"~\AppData\Local\Programs\R"),
                        ]
                        for path in checked_paths:
                            exists = os.path.exists(path)
                            st.write(f"- {path}: {'✅ Var' if exists else '❌ Yok'}")
                            if exists:
                                try:
                                    subdirs = [d for d in os.listdir(path) if d.startswith("R-")]
                                    if subdirs:
                                        st.write(f"  → Bulunan R sürümleri: {', '.join(subdirs)}")
                                except:
                                    pass
                    
                    st.info("""
                    **R'yi yüklemek için:**
                    1. https://cran.r-project.org/bin/windows/base/ adresinden R'yi indirin ve kurun
                    2. Kurulumdan sonra uygulamayı yeniden başlatın
                    3. Veya yan menüden **"Rscript Yolu (Manuel)"** alanına Rscript.exe'nin tam yolunu girin
                    
                    **R kurulu mu kontrol etmek için:**
                    - Windows'ta `C:\\Program Files\\R\\` klasörünü kontrol edin
                    - Veya PowerShell'de `Rscript --version` komutunu çalıştırın
                    - R kuruluysa, `C:\\Program Files\\R\\R-4.x.x\\bin\\Rscript.exe` yolunu yan menüye girin
                    """)
                    if os.path.exists(temp_filename):
                        os.remove(temp_filename)
                else:
                    # Run R script
                    with st.spinner("🔄 Grafikler oluşturuluyor... Bu işlem birkaç saniye sürebilir."):
                        result = subprocess.run(
                            [rscript_cmd, "charts.R", temp_filename],
                            capture_output=True,
                            text=True,
                            timeout=60
                        )
                    
                    if result.returncode == 0:
                        st.success("✅ Grafikler başarıyla oluşturuldu!")
                        st.code(result.stdout, language="text")
                        
                        # Display generated charts
                        plot_files = sorted(glob.glob("plots/*.png"))
                        
                        if plot_files:
                            st.markdown("---")
                            st.header("📈 Oluşturulan Grafikler")
                            
                            # Display charts in a grid
                            chart_names = [
                                "Histogram", "Yoğunluk Grafiği", "Kutu Grafiği", "Keman Grafiği",
                                "Dağılım Grafiği", "Baloncuk Grafiği", "Isı Haritası", "Çizgi Grafiği",
                                "Sütun Grafiği", "Ağaç Haritası/Kutupsal"
                            ]
                            
                            # Create grid layout: 2 columns
                            for i in range(0, len(plot_files), 2):
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    if i < len(plot_files):
                                        st.subheader(f"{i+1}. {chart_names[i] if i < len(chart_names) else 'Grafik'}")
                                        st.image(plot_files[i], use_container_width=True)
                                
                                with col2:
                                    if i+1 < len(plot_files):
                                        st.subheader(f"{i+2}. {chart_names[i+1] if i+1 < len(chart_names) else 'Grafik'}")
                                        st.image(plot_files[i+1], use_container_width=True)
                        else:
                            st.warning("⚠️ Hiç grafik dosyası oluşturulmadı. Yukarıdaki R script çıktısını kontrol edin.")
                        
                        # Clean up temp file
                        if os.path.exists(temp_filename):
                            os.remove(temp_filename)
                            
                    else:
                        st.error("❌ R script çalıştırılırken hata oluştu:")
                        st.code(result.stderr, language="text")
                        st.code(result.stdout, language="text")
                        
                        # Clean up temp file
                        if os.path.exists(temp_filename):
                            os.remove(temp_filename)
                        
            except subprocess.TimeoutExpired:
                st.error("⏱️ R script çalışma süresi doldu. Lütfen veri dosyanızı kontrol edin.")
            except FileNotFoundError:
                st.error("❌ R veya Rscript bulunamadı.")
                st.info("""
                **R'yi yüklemek için:**
                - Windows: https://cran.r-project.org/bin/windows/base/ adresinden indirin
                - Kurulumdan sonra R'yi PATH'e ekleyin veya uygulamayı yeniden başlatın
                - Alternatif olarak, R'nin kurulu olduğu tam yolu belirtin
                """)
            except Exception as e:
                st.error(f"❌ Bir hata oluştu: {str(e)}")

# ============================================================================
# TAB 2: GRAPHIC DETECTIVE
# ============================================================================
with tab2:
    st.header("🕵️ Grafik Dedektifi")
    st.markdown("Bir grafik görseli yükleyin, yapay zeka türünü belirleyip yeniden oluşturmak için R (ggplot2) kodu üretecek")
    
    uploaded_image = st.file_uploader(
        "Bir görsel dosyası seçin",
        type=['png', 'jpg', 'jpeg'],
        help="AI analizi için bir grafik görseli yükleyin"
    )

    if uploaded_image is not None:
        # Display uploaded image
        image = Image.open(uploaded_image)
        st.image(image, caption="Yüklenen Grafik", use_container_width=True)
        
        if not api_key:
            st.warning("⚠️ Bu özelliği kullanmak için lütfen yan menüden Google Gemini API anahtarınızı girin.")
        else:
            if st.button("🔍 Gemini ile Grafik Analiz Et", type="primary", use_container_width=True):
                try:
                    # Configure Gemini
                    genai.configure(api_key=api_key)
                    
                    # First, try to get available models from API dynamically
                    available_models = []
                    try:
                        with st.spinner("🔍 Mevcut modeller kontrol ediliyor..."):
                            for m in genai.list_models():
                                if 'generateContent' in m.supported_generation_methods:
                                    available_models.append(m.name)
                    except Exception as e:
                        st.warning(f"⚠️ Model listesi alınamadı, varsayılan listeyi kullanıyoruz: {str(e)}")
                    
                    # Priority order: prefer free tier compatible models first
                    # Free tier models (no quota restrictions)
                    free_tier_models = [
                        "models/gemini-1.5-flash",
                        "gemini-1.5-flash",
                        "models/gemini-1.5-flash-001",
                        "gemini-1.5-flash-001",
                        "models/gemini-1.5-pro",
                        "gemini-1.5-pro",
                        "models/gemini-1.5-pro-001",
                        "gemini-1.5-pro-001",
                    ]
                    
                    # Paid/experimental models (may have quota restrictions)
                    paid_models = [
                        "models/gemini-2.0-flash",
                        "models/gemini-2.0-flash-exp",
                    ]
                    
                    # Combine: free tier first, then paid
                    preferred_models = free_tier_models + paid_models
                    
                    # If we got available models from API, filter to only those
                    if available_models:
                        # Filter preferred models to only those available
                        model_names = [m for m in preferred_models if m in available_models]
                        # Add any other available models as fallback
                        for m in available_models:
                            if m not in model_names and 'gemini' in m.lower():
                                model_names.append(m)
                    else:
                        # Fallback to hardcoded list if API listing fails
                        model_names = preferred_models
                    
                    # Prepare prompt with data-to-viz.com reference
                    prompt = """Sen kıdemli bir Veri Görselleştirme Uzmanısın ve R programlama dili (özellikle ggplot2) konusunda otoritesin. Referans kaynağın 'data-to-viz.com' ve 'r-graph-gallery.com'.

Görevlerin:
1. Sana gönderilen grafik görselini detaylı analiz et.
2. Bu grafiğin türünü tam olarak belirle (Örn: Histogram, Scatter Plot, Violin Plot, Boxplot, Heatmap, Ridgeline, Dendrogram, Chord Diagram, Sankey Diagram, vb.).
3. Bu grafiğin hangi VERİ TÜRLERİ için uygun olduğunu belirt:
   - Numeric (sayısal): Tek sayısal değişken, İki sayısal değişken, Üç sayısal değişken, Birçok sayısal değişken
   - Categoric (kategorik): Tek kategorik değişken, İki veya daha fazla kategorik değişken
   - Numeric & Categoric: Sayısal ve kategorik değişkenlerin kombinasyonu
   - Time Series: Zaman serisi verileri
   - Network: Ağ/graf verileri
   - Maps: Coğrafi/konumsal veriler
4. Bu grafiği R (ggplot2) ile oluşturmak için gerekli olan "Temsili Kodu" yaz. Kod, kullanıcı verisi olmasa bile çalışabilir 'dummy data' içermelidir.
5. Eğer görsel estetikse (JAMA Network standartlarında), kullanılan renk paleti ve tema hakkında yorum yap.

Yanıtını şu bölümlerle net bir şekilde formatla:

## Grafik Türü
[Grafik türünün tam adı ve kısa açıklaması]

## Uygun Veri Türleri
[Bu grafiğin hangi veri türleri için uygun olduğunu listeleyin]

## R (ggplot2) Temsili Kodu
```r
[Çalıştırılabilir R kodu, dummy data ile]
```

## Açıklama
[Grafiğin amacı, kullanım alanları ve önemli notlar]

Referans: data-to-viz.com yaklaşımını takip ederek, veri türüne göre uygun grafik seçimini vurgula."""

                    # Try each model until one works
                    success = False
                    last_error = None
                    
                    status_placeholder = st.empty()
                    
                    for model_name in model_names:
                        try:
                            status_placeholder.info(f"🔄 '{model_name}' modeli deneniyor...")
                            model = genai.GenerativeModel(model_name)
                            
                            # Attempt generation
                            response = model.generate_content([prompt, image])
                            
                            # If we get here, it worked
                            success = True
                            status_placeholder.empty() # Clear status
                            if model_name != model_names[0]:
                                st.success(f"✅ '{model_name}' modeli ile başarıyla analiz edildi.")
                            
                            # Display results
                            st.markdown("---")
                            st.subheader("🧠 AI Analiz Sonucu")
                            
                            # Try to extract code blocks
                            response_text = response.text
                            
                            # Display full response
                            st.markdown(response_text)
                            
                            # Try to extract and display code separately if present
                            if "```" in response_text:
                                st.markdown("---")
                                st.subheader("📝 Çıkarılan R Kodu")
                                # Extract code blocks
                                import re
                                code_blocks = re.findall(r'```(?:r|R)?\n(.*?)```', response_text, re.DOTALL)
                                if code_blocks:
                                    for i, code_block in enumerate(code_blocks, 1):
                                        st.code(code_block.strip(), language="r")
                                else:
                                    # Try without language specifier
                                    code_blocks = re.findall(r'```\n(.*?)```', response_text, re.DOTALL)
                                    for i, code_block in enumerate(code_blocks, 1):
                                        st.code(code_block.strip(), language="r")
                            
                            # Break loop on success
                            break
                            
                        except Exception as e:
                            error_str = str(e)
                            last_error = error_str
                            
                            # Check if it's a quota error or other transient error
                            if "429" in error_str or "quota" in error_str.lower() or "Quota exceeded" in error_str:
                                st.warning(f"⚠️ '{model_name}' kotası dolu, bir sonraki model deneniyor...")
                                continue
                            else:
                                st.warning(f"⚠️ '{model_name}' hatası: {str(e)}. Bir sonraki model deneniyor...")
                                continue
                    
                    if not success:
                        status_placeholder.empty()
                        st.error("❌ Tüm modeller denendi ancak başarısız oldu.")
                        if last_error:
                            st.error(f"Son hata: {last_error}")
                            
                        st.warning("""
                        **Olası Çözümler:**
                        1. **Bekleyin**: API kotaları genellikle dakikalıktır, birkaç dakika bekleyin.
                        2. **API Anahtarı**: Anahtarınızın geçerli olduğundan emin olun.
                        3. **VPN/Proxy**: Bazen bağlantı sorunları olabilir.
                        """)
                    
                except Exception as e:
                    st.error(f"❌ Görsel analiz edilirken hata oluştu: {str(e)}")
                    st.info("💡 API anahtarınızın geçerli olduğundan ve kotanızın yeterli olduğundan emin olun.")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "Smart Chart AI | Streamlit, R (ggplot2) ve Google Gemini 1.5 Flash ile desteklenmektedir"
    "</div>",
    unsafe_allow_html=True
)

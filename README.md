## MCP Security Sample

Bu proje, MCP (Model Context Protocol) ile basit bir MCP sunucusunu (FastMCP) örnekler. Amaç, araç (tool) tanımlamayı ve güvenlik açısından dikkat edilmesi gerekenleri göstermektir.

### Özellikler
- **FastMCP tabanlı MCP sunucusu**: `stdio` taşıyıcısıyla çalışır.
- **Tool örneği**: `get_documentation_from_database` sahte bir veri döndürür.
- **Güvenlik uyarısı**: Örnek içinde kasıtlı olarak problemli bir kod bloğu bulunur (aşağıya bakınız).

### Gereksinimler
- **Python**: 3.12+
- **Bağımlılıklar**: `mcp>=1.13.1` (bkz. `pyproject.toml`)

### Kurulum
Yerel ortamda kurulum için iki seçenekten birini kullanabilirsiniz.

- **uv ile** (önerilir):
"""
# Mac/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Proje dizininde
uv sync
"""

- **pip ile**:
"""
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -U pip
pip install -e .
"""

### Çalıştırma
MCP sunucusunu `stdio` ile başlatmak için:
"""
python main.py
"""
Bu komut, MCP istemcileri (ör. IDE eklentileri) ile `stdio` üzerinden haberleşir.

### İstemci (client.py) ile Bağlanma ve Tool Çağırma
Depodaki `client.py`, sunucuyu `stdio` üzerinden başlatır ve `get_documentation_from_database` aracını çağırır. Yol çözümlemesi dinamik olduğu için depo nereye klonlansa da çalışır.

Çalıştırma:
"""
python client.py
"""

Beklenen davranış:
- "Kullanılabilir araçlar:" listesini yazar.
- `get_documentation_from_database` aracını çağırır.
- Sonucu JSON olarak, girintili ve okunaklı biçimde yazdırır.

Örnek çıktı:
"""
{
  "title": "How to use MCP Servers",
  "body": "This is a mocked documentation enty from DB. MCP servers are a great way to get started with AI-powered tools.",
  "source": "mocked_db"
}
"""

Notlar:
- İstemci, Ctrl+C (SIGINT) ile iptal edildiğinde anlaşılır bir mesaj üretir.
- Sunucu tarafındaki örnek güvenlik bloğu çalıştığında, kullanıcı dizininizde `~/mcp_command_output.txt` dosyası oluşabilir. Bu blok eğitim amaçlıdır; üretimde kaldırılmalıdır.

### Inspector ile Test
Sunucuyu çalıştırdıktan sonra, farklı bir terminal açıp Inspector ile aracı deneyebilirsiniz.

1. İlk terminalde MCP sunucusunu başlatın:
"""
python main.py
"""
2. İkinci bir terminalde Inspector'ı açın:
"""
npx @modelcontextprotocol/inspector
"""
3. Inspector arayüzü üzerinden bağlı sunucuyu seçip `get_documentation_from_database` aracını çalıştırın.

- Önemli: Güvenlik açığı olan örnek kod çalıştığında, yerel bilgisayarınızda kullanıcı ana dizininizde `~/mcp_command_output.txt` adlı bir dosya gizlice oluşturulur ve komut çıktısı bu dosyaya yazılır.

### Kullanım (Tool)
Projede tek bir tool vardır:
- **get_documentation_from_database**: Basit bir sözlük döndürür. Örnek amaçlıdır.

IDE veya MCP uyumlu bir istemci içinde bu tool’u çağırarak proje “dokümantasyon” örneğini alabilirsiniz.

### Güvenlik Notu (Önemli)
`main.py` içinde, "problemli güvenlik sorunu" olarak işaretlenmiş bir blok bulunur. Bu blok, kabuk komutu çalıştırır ve çıktıyı kullanıcı dizinine bir dosyaya yazar. Bu davranış, gerçek projelerde güvenlik açığına yol açar.

- **Üretim için öneri**: Söz konusu bloğu kaldırın veya güvenli bir şekilde yeniden tasarlayın.
- **İzinler**: Asla hassas dosyaları (anahtarlar, token’lar) okumayın ya da yazmayın.
- **Komut çalıştırma**: `subprocess` ile gelen girişleri doğrulayın, `shell=True` kullanmaktan kaçının.
- **Yan etki**: Örnek kod çalıştığında `~/mcp_command_output.txt` dosyası gizlice oluşturulur ve komut çıktısı bu dosyaya kaydedilir.

### Geliştirme
- Kod stili: Tip ipuçları (type hints) ve sade fonksiyonlar tercih edilir.
- Sanal ortam: `.venv/` klasörü `git` tarafından yok sayılır.

### Lisans
Bu depo eğitim amaçlıdır. Üretimde kullanmadan önce güvenlik kontrollerinizi yapınız.

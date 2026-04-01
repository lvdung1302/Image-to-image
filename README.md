# Leonardo Image Agent - Vietnamese E-commerce Marketing Banner Generator 🎨🤖

AI-powered Vietnamese e-commerce product marketing banner generator using Leonardo.ai Nano Banana 2 model with intelligent prompt enhancement.

## ✨ Key Features

### 🎯 Vietnamese E-commerce Marketing Banners
- **Fixed Layout Structure** - Professional Vietnamese e-commerce standard (1200x1200px)
- **Smart Composition** - Brand logo, product name, main product, capacity badge, voucher, gift, disclaimer
- **Theme Support** - Tết, Valentine, Christmas, Summer with appropriate decorations
- **Exact Input Values** - Displays voucher and product info exactly as provided (no AI hallucination)
- **Color Palette** - Midnight Blue, Lime Green, Beige with warm, inviting aesthetics
- **Typography** - Montserrat (titles) and Inter (details) for professional look

### 🧠 AI Prompt Enhancement Pipeline
- **Language Detection** - Auto-detect input language (Vietnamese, English, etc.)
- **Translation** - Translate any language to English for optimal generation
- **Enhancement** - Add rich visual details with AI
- **Product Marketing** - Specialized prompts for e-commerce banners

### 🎨 Image Generation
- **Leonardo.ai Nano Banana 2** - High-quality image generation
- **Text-to-Image** - Generate images from text descriptions
- **Image-to-Image** - Transform existing images with AI guidance
- **Multi-provider LLM** - OpenAI, Anthropic, Gemini support for prompt enhancement

## 📦 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/flux-image-agent.git
cd flux-image-agent

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

### Required API Keys

```bash
# Leonardo.ai (required)
LEONARDO_API_KEY=your_leonardo_api_key

# At least ONE LLM provider (for prompt enhancement)
OPENAI_API_KEY=sk-proj-your_key        # Option 1
ANTHROPIC_API_KEY=sk-ant-your_key      # Option 2
GOOGLE_API_KEY=AIzaSy_your_key         # Option 3 (recommended - free tier)
```

### Start Server

```bash
python -m app.main
# Server runs at http://localhost:8088
```

## 🚀 Usage

### Vietnamese Product Marketing Banner

Create professional Vietnamese e-commerce banners with fixed layout:

```python
import requests
import base64

# Encode product and gift images
with open("product.jpg", "rb") as f:
    product_base64 = base64.b64encode(f.read()).decode()

with open("gift.jpg", "rb") as f:
    gift_base64 = base64.b64encode(f.read()).decode()

# Generate banner
response = requests.post(
    "http://localhost:8088/api/images/generate",
    json={
        "prompt": "Tạo banner marketing sản phẩm cho Tết",
        "product_marketing": {
            "brand_name": "Le Petit Marseillais",
            "product_name": "KEM TAY THIÊN NHIÊN",
            "product_capacity": "75ml",
            "gift_description": "Bông tắm cao cấp",
            "voucher_discount": "20%",
            "theme": "Tết"
        },
        "input_image": product_base64,
        "gift_image": gift_base64,
        "parameters": {
            "width": 1200,
            "height": 1200
        }
    }
)

# Save result
if response.json()["success"]:
    result_base64 = response.json()["image_base64"]
    with open("banner.jpg", "wb") as f:
        f.write(base64.b64decode(result_base64))
```

### Layout Structure

```
┌─────────────────────────────────────────┐
│  Logo + "CỬA HÀNG CHÍNH HÃNG"          │ ← Brand Header
├─────────────────────────────────────────┤
│     [Product Name Banner]               │ ← Product Name
├──────────────┬──────────────────────────┤
│  VOUCHER 20% │                          │
│              │    [Product Image]       │ ← Main Product
│  QUÀ TẶNG    │         75ml ←           │    + Capacity Badge
│  KÈM:        │                          │
│              │                          │
│  [Gift]      │                          │
│              │                          │
│  *Disclaimer │                          │
└──────────────┴──────────────────────────┘
```

### Supported Themes

- **Tết** - Beige base with Light Orange/Pink gradient, cherry blossoms, lanterns
- **Valentine** - Light Pink/Orange gradient, hearts, roses
- **Christmas** - Light Green/Beige, snowflakes, ornaments
- **Summer** - Bright, vibrant colors

## 📝 API Documentation

Interactive API docs available at:
- **Swagger UI:** http://localhost:8088/docs
- **ReDoc:** http://localhost:8088/redoc

## 🎨 Design Specifications

### Typography
- **PRIMARY (Montserrat):** Titles, headings, product names, badges
- **SECONDARY (Inter):** Supporting text, descriptions, disclaimers

### Color Palette
**Primary Colors:**
- Midnight Blue (#191970) - Main text, titles
- Lime Green (#32CD32) - Highlights (use sparingly)
- Beige (#F5F5DC) - Backgrounds, warm tones

**Secondary Colors:**
- Light Orange (#FFB347), Light Green (#90EE90), Light Pink (#FFB6C1)
- Sable Black (#0F0F0F), Pearl White (#F8F6F0), Light Grey (#D3D3D3)

## 📚 Documentation

- **Vietnamese Guide:** [HUONG_DAN_SU_DUNG.md](HUONG_DAN_SU_DUNG.md) - Comprehensive Vietnamese documentation
- **Layout Updates:** [UPDATE_LAYOUT_SUMMARY.md](UPDATE_LAYOUT_SUMMARY.md) - Technical layout details
- **Recent Changes:** [CAP_NHAT_LAN_2.md](CAP_NHAT_LAN_2.md) - Latest updates and fixes
- **Change Summary:** [THAY_DOI_MOI_NHAT.md](THAY_DOI_MOI_NHAT.md) - Quick change summary

## 🧪 Testing

```bash
# Run test script
python test_product_marketing.py

# Or use example request
curl -X POST "http://localhost:8088/api/images/generate" \
  -H "Content-Type: application/json" \
  -d @examples/product_marketing_tet_request.json
```

## 🔧 Configuration

### Environment Variables

```bash
# Leonardo.ai
LEONARDO_API_KEY=your_key
LEONARDO_MODEL=nano-banana-2
LEONARDO_TIMEOUT=120
LEONARDO_MAX_RETRIES=3

# LLM Provider (choose one)
DEFAULT_LLM_PROVIDER=gemini  # openai, anthropic, gemini
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
GOOGLE_API_KEY=your_key

# Server
SERVICE_PORT=8088
SERVICE_API_KEY=  # Optional: leave empty to disable auth
```

## 🐛 Troubleshooting

**"Invalid API key"**
- Check API key format in `.env`
- Leonardo.ai: Get from https://cloud.leonardo.ai/

**"LLM provider not configured"**
- Ensure at least one LLM API key is set
- Check `DEFAULT_LLM_PROVIDER` matches your configured provider

**Voucher shows wrong value**
- System now displays EXACT input value (e.g., "20%" stays "20%")
- No AI hallucination or value changes

## 📄 License

MIT License - Feel free to use in your projects!

## 🔗 Links

- **Leonardo.ai:** https://leonardo.ai/
- **Leonardo.ai API Docs:** https://docs.leonardo.ai/
- **OpenAI:** https://platform.openai.com/
- **Anthropic:** https://www.anthropic.com/
- **Google AI:** https://ai.google.dev/

---

Made with ❤️ for Vietnamese E-commerce

### 1. Product Marketing Image (Vietnamese E-commerce Layout)

**Endpoint:** `POST /api/images/generate`

Create professional Vietnamese e-commerce product banners with fixed layout (1200x1200px):

```bash
curl -X POST "http://localhost:8088/api/images/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Tạo banner marketing sản phẩm cho Tết",
    "product_marketing": {
      "brand_name": "Le Petit Marseillais",
      "product_name": "KEM TAY THIÊN NHIÊN",
      "product_capacity": "75ml",
      "gift_description": "Bông tắm cao cấp màu hồng và trắng",
      "voucher_discount": "20%",
      "theme": "Tết"
    },
    "input_image": "base64_encoded_product_image",
    "gift_image": "base64_encoded_gift_image",
    "parameters": {
      "width": 1200,
      "height": 1200
    }
  }'
```

**Layout Structure (Fixed):**
- **Top**: Brand logo + "CỬA HÀNG CHÍNH HÃNG" text
- **Below logo**: Product name in decorative banner (Deep Navy Blue)
- **Right side (55%)**: Main product image (largest element) + capacity badge (floating separately)
- **Left side (40%)**: Voucher badge + "QUÀ TẶNG" label + gift image
- **Bottom-left**: Disclaimer text (2 lines)
- **Background**: Festive theme (Tết: red with decorations, Valentine: pink/red, Christmas: green/white)

**Supported Themes:**
- `Tết` - Vietnamese New Year (red, cherry blossoms, lanterns, fireworks)
- `Valentine` - Valentine's Day (pink/red, hearts, roses)
- `Christmas` - Christmas (green/white, snowflakes, ornaments)
- `Summer` - Summer theme (bright, vibrant colors)

**Important Notes:**
- Product image is preserved exactly as uploaded (no modifications)
- Capacity badge is a separate UI element (not drawn on product)
- Gift image colors are preserved exactly (black stays black, pink stays pink)
- All text uses Montserrat (titles) or Inter (details) fonts
- Size: 1200x1200px, <2MB

### 2. Image-to-Image Transformation (NEW!)

**Endpoint:** `POST /api/images/generate`

Transform existing images with AI using Leonardo.ai:

```bash
curl -X POST "http://localhost:8088/api/images/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Transform this into a professional product photo with clean white background and studio lighting",
    "input_image": "base64_encoded_image_here",
    "parameters": {
      "width": 1200,
      "height": 1200
    }
  }'
```

### 3. AI-Enhanced Generation

**Endpoint:** `POST /api/images/generate`

```bash
curl -X POST "http://localhost:8088/api/images/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Một cô gái đang đọc sách trong thư viện",
    "parameters": {
      "width": 1200,
      "height": 1200
    },
    "enhancement_config": {
      "enable_translation": true,
      "enable_enhancement": true,
      "enable_style_filter": true,
      "llm_provider": "gemini"
    }
  }'
```

**Response:**
```json
{
  "success": true,
  "image_base64": "iVBORw0KGgoAAAANSUhEUgAA...",
  "enhanced_prompt_info": {
    "original_prompt": "Một cô gái đang đọc sách trong thư viện",
    "enhanced_prompt": "Medium shot, young woman with long dark hair, wearing casual clothing, sitting at wooden desk in cozy library, reading an open book, surrounded by tall bookshelves filled with books, warm ambient lighting from desk lamp, peaceful and studious atmosphere, soft natural light from window, consistent 2D illustration style...",
    "detected_language": "vi",
    "translation_applied": true,
    "style_filter_applied": true,
    "enhancement_applied": true,
    "processing_time": 3.5
  },
  "generation_time": 8.2,
  "total_time": 11.7
}
```

### 4. Batch Generation

**Endpoint:** `POST /api/images/generate-batch`

```bash
curl -X POST "http://localhost:8088/api/images/generate-batch" \
  -H "Content-Type: application/json" \
  -d '{
    "prompts": [
      "A peaceful mountain landscape",
      "Một con mèo dễ thương",
      "Un café parisien"
    ],
    "enhancement_config": {
      "enable_translation": true,
      "enable_enhancement": true
    }
  }'
```

### 5. Direct Generation (No AI Enhancement)

**Endpoint:** `POST /api/images/generate-direct`

```bash
curl -X POST "http://localhost:8088/api/images/generate-direct" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Close-up, young woman with wavy brown hair, reading a book in a cozy library, warm lighting, peaceful atmosphere, consistent 2D illustration style",
    "parameters": {
      "width": 1200,
      "height": 1200
    }
  }'
```

### 6. Health Check

```bash
curl "http://localhost:8088/api/images/health"
```

## 🎯 Enhancement Pipeline

### How It Works

```
User Input (any language)
    ↓
[1] Language Detection
    ↓
[2] Translation to English (if needed)
    ↓
[3] AI Enhancement (add details)
    ↓
[4] Style Filter (consistency)
    ↓
[5] FLUX Generation
    ↓
Final Image
```

### Example Transformation

**Original (Vietnamese):**
```
"Một cô gái đọc sách"
```

**After Translation:**
```
"A girl reading a book"
```

**After Enhancement:**
```
"Medium shot, young woman with long dark hair, wearing casual yellow t-shirt, 
sitting at wooden desk, reading an open book with focused expression, 
cozy library setting with bookshelves in background, warm ambient lighting 
from desk lamp, peaceful and studious atmosphere"
```

**After Style Filter:**
```
"Medium shot, young woman with long dark hair, wearing casual yellow t-shirt, 
sitting at wooden desk, reading an open book with focused expression, 
cozy library setting with bookshelves in background, warm ambient lighting 
from desk lamp, peaceful and studious atmosphere, consistent 2D illustration 
style throughout entire image, flat art, anime aesthetic, unified art direction, 
clean anatomy, well-proportioned bodies, NOT 3D render, NOT photorealistic"
```

## 🎨 Prompt Tips

### Good Prompts
✅ Specific and descriptive
```
"Close-up, young woman with shoulder-length wavy brown hair, amber eyes, 
yellow t-shirt, sitting at cafe, warm afternoon light"
```

✅ Include camera angle
```
"Wide shot, mountain landscape at sunset, dramatic clouds, golden hour lighting"
```

✅ Describe mood and atmosphere
```
"Peaceful forest scene with morning mist, soft diffused lighting, serene atmosphere"
```

### Avoid
❌ Too vague
```
"A person"
```

❌ Generic quality terms (AI adds these automatically)
```
"high quality 4K detailed masterpiece"
```

## 🔧 Configuration Options

### Enhancement Config

```python
{
  "enable_translation": true,      # Translate non-English to English
  "enable_enhancement": true,      # Add visual details with AI
  "enable_style_filter": true,     # Apply consistency modifiers
  "llm_provider": "gemini"         # openai, anthropic, gemini
}
```

### Leonardo Parameters

```python
{
  "width": 1200,                   # 256-2048
  "height": 1200                   # 256-2048
}
```

## 📊 Performance

| Operation | Time | Notes |
|-----------|------|-------|
| Language Detection | ~0.5s | Fast LLM call |
| Translation | ~1-2s | If needed |
| Enhancement | ~2-3s | AI adds details |
| Style Filter | ~1s | Apply modifiers |
| FLUX Generation | ~8-15s | Depends on server load |
| **Total (with AI)** | ~12-20s | Full pipeline |
| **Total (direct)** | ~8-15s | Skip AI enhancement |

## 🐛 Troubleshooting

### "Invalid API key format"
- Check API key format:
  - Leonardo.ai: Get from https://cloud.leonardo.ai/
  - OpenAI: `sk-`
  - Anthropic: `sk-ant-`
  - Gemini: `AIzaSy`

### "LLM provider not configured"
- Ensure at least one LLM API key is set in `.env`
- Check `DEFAULT_LLM_PROVIDER` matches your configured provider

### "Leonardo API timeout"
- Increase `LEONARDO_TIMEOUT` in `.env`
- Leonardo servers may be busy, try again later

### Images have inconsistent style
- Ensure `enable_style_filter: true` in enhancement config
- Try using a specific `LEONARDO_STYLE_ID` in `.env`

## 📚 Architecture

```
flux-image-agent/
├── agents/                    # AI Agent for prompt enhancement
│   ├── models/               # LLM providers (OpenAI, Anthropic, Gemini)
│   ├── prompt_engineering/   # System prompts for each stage
│   └── image_agent.py        # Main pipeline orchestrator
├── app/
│   ├── controllers/          # FastAPI routes
│   ├── services/             # Business logic
│   └── middlewares/          # Logging, etc.
├── services/
│   └── leonardo_service.py   # Leonardo.ai API client
├── config.py                 # Settings management
├── dto.py                    # Data models
└── pyproject.toml            # Dependencies
```

## 🔗 Links

- **Leonardo.ai:** https://leonardo.ai/
- **Leonardo.ai API Docs:** https://docs.leonardo.ai/
- **OpenAI:** https://platform.openai.com/
- **Anthropic:** https://www.anthropic.com/
- **Google AI:** https://ai.google.dev/

## 🆕 What's New

### Leonardo.ai Integration! 🎉
- Switched to Leonardo.ai Nano Banana 2 model
- High-quality image generation with reference image support
- Full image-to-image transformation support
- Customizable style presets
- Professional results for product marketing

### Product Marketing Mode (Vietnamese E-commerce)
- Specialized AI prompts for Vietnamese e-commerce banners
- Fixed layout structure matching industry standards
- Elements: Brand logo + official store badge, product name banner, main product, capacity badge, voucher, gift, disclaimer
- Optimized for 1200x1200px format
- Automatic Vietnamese text rendering with proper diacritics
- Theme support: Tết, Valentine, Christmas, Summer
- Product image protection (no modifications to uploaded images)
- Separate capacity badge (UI overlay, not drawn on product)

### Enhanced Flexibility
- Support for both text-to-image and image-to-image workflows
- Optional base image input for all generation endpoints
- Product marketing template with structured inputs

## 📄 License

MIT License - Feel free to use in your projects!

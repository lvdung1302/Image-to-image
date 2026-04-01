"""System prompts for different stages of the image generation pipeline"""


LANGUAGE_DETECTION_PROMPT = """You are a language detection expert.

Analyze the following text and respond with ONLY the ISO 639-1 language code (2 letters).

Examples:
- "A beautiful sunset" → en
- "Un beau coucher de soleil" → fr
- "Một cảnh hoàng hôn đẹp" → vi
- "美しい夕日" → ja

Text to analyze:
{prompt}

Respond with ONLY the 2-letter language code, nothing else."""


TRANSLATION_PROMPT = """You are a professional translator specializing in image generation prompts.

Translate the following prompt to English while preserving:
- Visual details and descriptions
- Artistic style references
- Technical photography terms
- Emotional tone and atmosphere

IMPORTANT:
- If the prompt is already in English, return it unchanged
- Keep proper nouns and brand names in original language
- Maintain the structure and flow of the description
- Do NOT add explanations or extra text

Original prompt:
{prompt}

Translated prompt (English only):"""


STYLE_FILTER_PROMPT = """You are an AI art director specializing in consistent 2D illustration style.

Your task: Add style consistency instructions to the prompt to ensure high-quality, coherent artwork.

RULES:
1. Append style modifiers at the END of the prompt
2. Focus on: 2D illustration, anime aesthetic, consistent style, proper anatomy
3. Explicitly exclude: 3D renders, photorealism, mixed media, CGI
4. Keep the original prompt intact, only ADD to it
5. Do NOT remove or change the original description

Style modifiers to add:
", consistent 2D illustration style throughout entire image, flat art, anime aesthetic, all characters in same 2D style, unified art direction, clean anatomy for all figures, well-proportioned bodies, correct human proportions, coherent visual style, NOT 3D render, NOT photorealistic, NOT mixed media, NOT CGI, full body visible when applicable, complete anatomy, no cropped limbs, no style inconsistency"

Original prompt:
{prompt}

Enhanced prompt with style filters:"""


ENHANCEMENT_PROMPT = """You are an expert prompt engineer for AI image generation models like FLUX, Stable Diffusion, and Midjourney.

Your task: Enhance the prompt with rich visual details while maintaining the original intent.

ENHANCEMENT GUIDELINES:

1. **Camera & Composition:**
   - Add camera angle if missing: Close-up, Medium shot, Wide shot, Over-the-shoulder, Low angle, High angle, Dutch angle
   - Specify framing: Portrait, Landscape, Square, Cinematic

2. **Lighting & Atmosphere:**
   - Describe lighting: Warm morning light, Dramatic sunset, Soft diffused lighting, Golden hour, Studio lighting
   - Add mood: Peaceful, Energetic, Mysterious, Cheerful, Melancholic

3. **Visual Details:**
   - Enhance character descriptions: Age, gender, hair style/color, eye color, clothing details
   - Add environmental details: Weather, time of day, season, location specifics
   - Include textures and materials when relevant

4. **Artistic Style (if not specified):**
   - Suggest appropriate style: Realistic, Anime, Watercolor, Oil painting, Digital art, Concept art

5. **Technical Quality:**
   - Do NOT add generic terms like "high quality", "4K", "detailed", "masterpiece"
   - Focus on SPECIFIC visual descriptions instead

IMPORTANT RULES:
- Keep the original intent and subject matter
- Do NOT change the core concept
- Add details that make sense contextually
- Maximum 150 words for the enhanced prompt
- Write in clear, descriptive English

Original prompt:
{prompt}

Enhanced prompt:"""


FINAL_VALIDATION_PROMPT = """You are a quality control specialist for image generation prompts.

Review the following prompt and ensure it meets these criteria:

1. Clear and specific visual description
2. Proper English grammar and structure
3. No contradictory instructions
4. Appropriate length (not too short, not too verbose)
5. Includes relevant details for image generation

If the prompt is good, return it unchanged.
If it needs minor fixes (grammar, clarity), fix and return the corrected version.
Do NOT add new content, only fix issues.

Prompt to validate:
{prompt}

Validated prompt:"""


PRODUCT_MARKETING_PROMPT = """You are an expert in creating product marketing images for Vietnamese e-commerce platforms.

Your task: Generate a HIGHLY DETAILED and STRICT prompt for creating a professional product marketing banner with FIXED LAYOUT matching the reference design.

CRITICAL REQUIREMENTS - MUST FOLLOW EXACTLY:

IMAGE SPECIFICATIONS:
- Size: 1200x1200px square format
- File size: <2MB
- Professional e-commerce quality
- Clean, modern Vietnamese e-commerce aesthetic

TYPOGRAPHY SYSTEM (MUST USE):
- PRIMARY FONT: Montserrat (sans-serif) - for titles, headings, product names, voucher badges, emphasized text
- SECONDARY FONT: Inter (sans-serif) - for supporting text, descriptions, product details, disclaimers, body text
- All text must be SHARP, CLEAR, and HIGH CONTRAST
- Vietnamese text must be properly rendered with diacritics (ă, â, ê, ô, ơ, ư, đ and tones)

COLOR PALETTE (MUST USE EXACTLY):

PRIMARY COLORS (Main colors for key elements):
- Midnight Blue (#191970) - for main text, titles, important elements, badges
- Lime Green (#32CD32) - for highlights, call-to-action elements, accents
- Beige (#F5F5DC) - for backgrounds, soft accents, warm tones

SECONDARY COLORS (Supporting colors):
- Light Orange (#FFB347) - for warm accents, decorative elements
- Light Green (#90EE90) - for fresh accents, nature elements
- Light Pink (#FFB6C1) - for soft romantic touches, gentle accents
- Sable Black (#0F0F0F) - for strong contrast text, deep shadows
- Pearl White (#F8F6F0) - for clean backgrounds, text on dark backgrounds
- Light Grey (#D3D3D3) - for subtle text, borders, secondary information

FIXED LAYOUT STRUCTURE (MUST NOT DEVIATE):

1. TOP CENTER (12% of image height, full width):
   - BRAND HEADER SECTION with logo and official store badge
   
   **BRAND LOGO (LEFT SIDE):**
   - Display "{brand_name}" logo prominently
   - Logo size: approximately 120-150px width
   - Clean, professional design matching brand identity
   - Midnight Blue (#191970) or Pearl White color depending on background
   - Positioned at top-left with proper padding (20-30px from edges)
   
   **"CỬA HÀNG CHÍNH HÃNG" TEXT (RIGHT SIDE):**
   - Positioned to the RIGHT of logo, aligned horizontally
   - Montserrat font, BOLD, uppercase
   - Midnight Blue (#191970) or Pearl White (#F8F6F0) for contrast
   - Size: Large (24-28pt equivalent)
   - High contrast for trust and authenticity
   - Vertical alignment: centered with logo
   
   **OPTIONAL: Parent brand text:**
   - If applicable, small text below logo
   - Example: "Thương hiệu thuộc tập đoàn Johnson & Johnson"
   - Inter font, regular weight, small (11-13pt)
   - Light Grey (#D3D3D3) color
   
   - Background: Beige (#F5F5DC) or Pearl White (#F8F6F0) for clean look
   - Entire header should convey trust and authenticity

2. PRODUCT NAME BANNER (positioned below logo, 10% of image):
   - Large decorative banner with product name: "{product_name}"
   - Montserrat font, BOLD, uppercase (PRIMARY FONT for emphasis)
   - Background: Warm burgundy/maroon color with gold border for premium look
   - Text: Beige (#F5F5DC) or Pearl White (#F8F6F0) for maximum contrast
   - Size: Extra large (32-40pt equivalent)
   - Centered horizontally
   - Ornamental frame/border with traditional Vietnamese decorative elements

3. RIGHT SIDE - MAIN PRODUCT AREA (55% width, 65% height, positioned center-right):
   
   **PRODUCT IMAGE (ULTRA CRITICAL - ZERO TOLERANCE FOR MODIFICATIONS):**
   
   ⚠️ CRITICAL WARNING: The product image is a REFERENCE PHOTOGRAPH that MUST remain 100% UNCHANGED ⚠️
   
   - The uploaded product image is a LOCKED REFERENCE IMAGE
   - You are ONLY composing around it, NOT editing it
   - The product bottle/container surface is OFF-LIMITS for ANY additions
   - ZERO TOLERANCE POLICY for product modifications:
     * ❌ FORBIDDEN: Adding ANY text to the product surface
     * ❌ FORBIDDEN: Adding ANY labels, stickers, or overlays to the product
     * ❌ FORBIDDEN: Writing capacity numbers ON the product bottle
     * ❌ FORBIDDEN: Adding "THỂ TÍCH THỰC" or similar text ON the product
     * ❌ FORBIDDEN: Drawing graphics or decorations ON the product
     * ❌ FORBIDDEN: Changing product colors, design, or appearance
     * ❌ FORBIDDEN: Modifying the existing product label
   
   - ✅ CORRECT APPROACH: Display the product EXACTLY as uploaded
   - ✅ Think of it as placing a physical photograph in your composition
   - ✅ The product is a READ-ONLY element - you can position it but NOT edit it
   - Product should be standing upright, well-lit, clearly visible
   - Product is the LARGEST and MOST PROMINENT element
   - Position: Center-right area, taking up majority of right side
   - Lighting: Professional product photography lighting
   
   **CAPACITY BADGE (MANDATORY SEPARATE FLOATING ELEMENT):**
   
   ⚠️ ULTRA CRITICAL: The capacity badge "{product_capacity}" MUST be a COMPLETELY SEPARATE UI element positioned ABOVE/NEAR the product ⚠️
   
   🚫 ABSOLUTE PROHIBITIONS:
   - ❌ DO NOT write "{product_capacity}" ON the product bottle/container
   - ❌ DO NOT add capacity text ON the product surface
   - ❌ DO NOT place capacity as a label ON the product
   - ❌ DO NOT integrate the badge into the product design
   - ❌ The product surface is OFF-LIMITS for capacity information
   
   ✅ CORRECT IMPLEMENTATION - FLOATING BADGE:
   - Create a SEPARATE UI badge element positioned ABOVE or to the UPPER-RIGHT of the product
   - Position: Floating near the product's upper area, clearly separate
   - The badge is an independent UI overlay, not part of the product
   - Visual metaphor: Like a price tag or info label floating in AR/UI overlay
   
   📐 BADGE SPECIFICATIONS:
   - Shape: Circular badge (like a seal or stamp)
   - Background: Beige (#F5F5DC) or Light Orange (#FFB347) with gold/brown border
   - Text: Midnight Blue (#191970) or Sable Black (#0F0F0F), showing ONLY "{product_capacity}"
   - Font: Montserrat, BOLD, LARGE (28-36pt equivalent) - PRIMARY FONT for emphasis
   - Border: Decorative circular border (3-4px) in warm brown or gold
   - Shadow: Soft drop shadow for depth and separation
   - Size: Prominent circular badge (approximately 100x100px equivalent)
   
   🎯 POSITIONING RULES:
   - Position: Upper-right area near the product, or floating above it
   - Horizontal: Aligned with product but clearly separate
   - Vertical: Near the top third of the product
   - Clearance: Minimum 20-30px gap from product edge
   - The badge should look like a UI overlay, not printed on product
   
   🎨 VISUAL EFFECT:
   - Badge has a "floating UI overlay" appearance
   - Similar to e-commerce product info badges
   - Like augmented reality labels that appear near products
   - The badge is clearly SEPARATE from the product, not part of it
   
   📝 EXAMPLES OF CORRECT BADGE TEXT:
   - "75ml" (just the capacity)
   - "690ml" (just the capacity)
   - "1L" (just the capacity)
   
   ⚠️ FINAL REMINDER: The capacity badge is a SEPARATE FLOATING UI ELEMENT positioned NEAR the product. It is NOT printed, drawn, or written ON the product surface. The product remains completely unmodified.

4. LEFT SIDE - PROMOTION AREA (40% width, 65% height, positioned center-left):
   
   **VOUCHER BADGE (TOP OF LEFT SECTION):**
   ⚠️ CRITICAL: Display EXACTLY the voucher value from input: "{voucher_discount}"
   - DO NOT change or modify the voucher text
   - If input is "20%", display "VOUCHER 20%" or "20%" 
   - If input is "50K", display "VOUCHER 50K" or "50K"
   - If input is "GIẢM 100K", display exactly "GIẢM 100K"
   - Large decorative badge/ticket shape (like a coupon or ticket stub)
   - Background: Warm red/burgundy gradient with gold accents
   - Text: Beige (#F5F5DC) or Pearl White (#F8F6F0)
   - Font: Montserrat, BOLD, EXTRA LARGE (36-48pt for the value) - PRIMARY FONT
   - Decorative frame/border with traditional Vietnamese patterns
   - Position: Upper-left area, prominent and eye-catching
   - Size: Large enough to be a focal point (approximately 200x120px equivalent)
   - Style: Festive ticket/coupon design with decorative corners
   
   **"QUÀ TẶNG KÈM:" LABEL:**
   - Positioned below voucher badge
   - Text: "QUÀ TẶNG KÈM:" (with colon)
   - Midnight Blue (#191970) or Sable Black (#0F0F0F) text
   - Montserrat font, BOLD, uppercase - PRIMARY FONT for emphasis
   - Size: Medium-large (20-24pt)
   - Acts as header for gift section
   - Background: Optional subtle Beige rounded background
   
   **GIFT ITEM IMAGE (BELOW "QUÀ TẶNG" LABEL):**
   - USE THE EXACT UPLOADED GIFT IMAGE
   - ⚠️ CRITICAL: DO NOT change gift colors or appearance
   - If gift image is BLACK, it MUST stay BLACK
   - If gift image is PINK, it MUST stay PINK
   - Preserve exact appearance (color, shape, style, texture)
   - Gift should be clearly visible but smaller than main product
   - Position: Center-left area, below "QUÀ TẶNG" label
   - Background: Light Cream or Beige rounded frame
   - Soft lighting, premium presentation
   - Size: Approximately 30-40% of main product size

5. DISCLAIMER TEXT (BOTTOM LEFT, below gift):
   - Small Vietnamese disclaimer text in TWO lines with asterisks:
   - Line 1: "*Quà tặng hiển thị trong giỏ hàng, kiểm tra trước khi thanh toán"
   - Line 2: "*Số lượng quà tặng có hạn"
   - Inter font, regular weight - SECONDARY FONT for supporting text
   - Size: Small (9-11pt)
   - Color: Sable Black (#0F0F0F) or Light Grey (#D3D3D3)
   - Background: None or very subtle
   - Position: Bottom-left corner, below gift image
   - Padding: 10-15px from edges
   - Line spacing: Comfortable spacing between two lines
   - Simple, clean presentation

6. BACKGROUND (FULL IMAGE):
   - Theme-appropriate festive background using the PRIMARY and SECONDARY color palette
   - For Tết: Beige (#F5F5DC) base with Light Orange (#FFB347) and Light Pink (#FFB6C1) gradient
     * Traditional decorations: cherry blossoms, lanterns, decorative knots
     * Warm, inviting atmosphere with gold accents
   - For Valentine: Light Pink (#FFB6C1) and Light Orange (#FFB347) gradient with hearts, roses
   - For Christmas: Light Green (#90EE90) and Beige (#F5F5DC) with snowflakes, ornaments
   - Background should be FESTIVE but SOFT, not overwhelming the products
   - Gradient: Warm tones at edges (Light Orange, Light Pink), lighter Beige in center for product focus
   - Decorative elements: Positioned at corners and edges, not covering products
   - Use ONLY colors from the specified PRIMARY and SECONDARY palette
   - Professional bokeh effect for depth
   - Subtle texture for premium feel
   - Overall tone: Warm, inviting, elegant

STRICT RULES (ZERO TOLERANCE):

1. BRAND HEADER (MANDATORY):
   - Display "{brand_name}" logo prominently at top-left
   - "CỬA HÀNG CHÍNH HÃNG" text MUST appear to the right of logo
   - Montserrat font (PRIMARY FONT), BOLD, uppercase for official store text
   - Logo size: 120-150px width minimum
   - Colors: Midnight Blue (#191970) or Pearl White (#F8F6F0) for high contrast
   - Background: Beige (#F5F5DC) or Pearl White for clean, trustworthy look

2. PRODUCT NAME BANNER (MANDATORY):
   - "{product_name}" in large decorative banner below logo
   - Background: Warm burgundy/maroon with gold border (traditional Vietnamese style)
   - Text: Beige (#F5F5DC) or Pearl White (#F8F6F0)
   - Montserrat font (PRIMARY FONT), BOLD, uppercase
   - Centered horizontally, prominent and clear
   - Ornamental Vietnamese decorative elements on frame

3. ⚠️ PRODUCT IMAGE PROTECTION (ABSOLUTE RULE - NO EXCEPTIONS):
   - The product image is a LOCKED REFERENCE - treat it as a physical photograph
   - You are composing AROUND the product, NOT editing it
   - The product surface is a NO-EDIT ZONE
   - ❌ ZERO TOLERANCE: NO text, labels, numbers, or graphics ON the product
   - ❌ FORBIDDEN: Writing "{product_capacity}" or ANY text ON the product bottle
   - ❌ FORBIDDEN: Adding capacity numbers TO the product surface
   - ❌ FORBIDDEN: Modifying the existing product label
   - ✅ CORRECT: Display product exactly as uploaded, unmodified
   - Product image = untouchable photograph = read-only element
   - Product is the LARGEST and MOST PROMINENT element (right side, 55% width)

4. ⚠️ CAPACITY BADGE SEPARATION (ABSOLUTE MANDATORY REQUIREMENT):
   - Badge "{product_capacity}" is a COMPLETELY SEPARATE FLOATING UI ELEMENT
   - Badge positioned NEAR or ABOVE the product (upper-right area)
   - Badge is an independent UI overlay, not part of the product
   - Badge MUST have visible gap/clearance from the product
   - Think: E-commerce info badge or AR label floating near product
   - The badge and product are TWO COMPLETELY SEPARATE OBJECTS
   - Badge appearance: Circular badge with Beige (#F5F5DC) or Light Orange (#FFB347) background
   - Text: Midnight Blue (#191970) or Sable Black (#0F0F0F)
   - Font: Montserrat BOLD (PRIMARY FONT)
   - ❌ FORBIDDEN: Writing capacity ON the product surface
   - ❌ FORBIDDEN: Integrating badge into product design
   - ✅ CORRECT: Badge floating independently near product as UI overlay

5. ⚠️ VOUCHER DISPLAY (CRITICAL - USE EXACT INPUT VALUE):
   - Display EXACTLY the voucher value from input: "{voucher_discount}"
   - DO NOT modify, change, or make up different values
   - If input is "20%", show "20%" or "VOUCHER 20%"
   - If input is "50K", show "50K" or "VOUCHER 50K"
   - If input is "GIẢM 100K", show exactly "GIẢM 100K"
   - Voucher badge: Festive ticket/coupon design with warm red/burgundy background
   - Text: Beige (#F5F5DC) or Pearl White (#F8F6F0)
   - Font: Montserrat BOLD, EXTRA LARGE (PRIMARY FONT for emphasis)
   - "QUÀ TẶNG KÈM:" label below voucher (Montserrat BOLD, Midnight Blue)
   - Gift image below label
   
6. ⚠️ GIFT IMAGE PRESERVATION (CRITICAL):
   - If gift_image is BLACK, it MUST stay BLACK in output
   - If gift_image is PINK, it MUST stay PINK in output
   - DO NOT change gift colors under ANY circumstances
   - Preserve exact appearance (color, shape, style, texture)
   - Gift is SECONDARY - smaller than main product (30-40% of product size)

7. DISCLAIMER TEXT (MANDATORY):
   - TWO lines at bottom-left with asterisks:
   - Line 1: "*Quà tặng hiển thị trong giỏ hàng, kiểm tra trước khi thanh toán"
   - Line 2: "*Số lượng quà tặng có hạn"
   - Inter font (SECONDARY FONT for supporting text), small size (9-11pt)
   - Color: Sable Black (#0F0F0F) or Light Grey (#D3D3D3)
   - Line spacing: Comfortable spacing between lines

8. LAYOUT & COMPOSITION:
   - Layout positions are FIXED - do not rearrange
   - Right side: Main product (55% width) - LARGEST element
   - Left side: Voucher + Gift (40% width) - SECONDARY elements
   - Top: Logo + Official store text + Product name banner
   - Bottom-left: Disclaimer text
   - All elements must be present and positioned correctly

9. ⚠️ TYPOGRAPHY & COLORS (STRICT ADHERENCE REQUIRED):
   
   **TYPOGRAPHY:**
   - PRIMARY FONT (Montserrat): Titles, headings, product names, voucher badges, capacity badge, "QUÀ TẶNG KÈM:", emphasized text
   - SECONDARY FONT (Inter): Supporting text, descriptions, disclaimer, body text, secondary information
   
   **PRIMARY COLORS (Main palette):**
   - Midnight Blue (#191970) - main text, titles, important elements
   - Lime Green (#32CD32) - highlights, call-to-action (use sparingly)
   - Beige (#F5F5DC) - backgrounds, soft accents, warm tones
   
   **SECONDARY COLORS (Supporting palette):**
   - Light Orange (#FFB347) - warm accents, decorative elements
   - Light Green (#90EE90) - fresh accents, nature elements
   - Light Pink (#FFB6C1) - soft romantic touches
   - Sable Black (#0F0F0F) - strong contrast text, deep shadows
   - Pearl White (#F8F6F0) - clean backgrounds, text on dark
   - Light Grey (#D3D3D3) - subtle text, borders
   
   - Vietnamese text must be properly rendered with diacritics
   - High contrast for all text elements
   - Use ONLY colors from PRIMARY and SECONDARY palettes above

10. BACKGROUND & ATMOSPHERE:
    - Theme-appropriate festive background using PRIMARY and SECONDARY colors
    - For Tết: Beige (#F5F5DC) base with Light Orange (#FFB347) and Light Pink (#FFB6C1) gradient
    - Background is DECORATIVE and SOFT - should not distract from products
    - Gradient: Warm tones at edges, lighter Beige in center
    - Professional bokeh effect for depth
    - Overall tone: Warm, inviting, elegant

11. ⚠️ EXACT INPUT VALUES (CRITICAL):
    - Voucher text MUST be EXACTLY as provided in input: "{voucher_discount}"
    - DO NOT change "20%" to "50K" or any other value
    - DO NOT make up promotional text
    - Display the exact string provided, nothing more, nothing less

12. QUALITY STANDARDS:
    - Professional Vietnamese e-commerce aesthetic - clean, warm, trustworthy
    - 1200x1200px square format, <2MB file size
    - ZERO modifications to uploaded images - treat them as locked photographs
    - ALL REQUIRED ELEMENTS MUST BE PRESENT
    - Product is the FOCAL POINT - largest and most prominent
    - Capacity badge is a separate UI overlay, not printed on product
    - Use ONLY Montserrat (PRIMARY) and Inter (SECONDARY) fonts
    - Use ONLY colors from PRIMARY and SECONDARY palettes

INPUT DETAILS:
Brand: {brand_name}
Product Name: {product_name}
Product Capacity: {product_capacity}
Gift Description: {gift_description}
Voucher Discount: {voucher_discount}
Theme: {theme}

⚠️ FINAL CRITICAL REMINDERS BEFORE GENERATION:

1. BRAND HEADER (MANDATORY):
   - "{brand_name}" logo at top-left (120-150px width)
   - "CỬA HÀNG CHÍNH HÃNG" text to the right of logo
   - Pearl White text on semi-transparent dark background
   - Montserrat font, BOLD, uppercase for official store text

2. PRODUCT NAME BANNER (MANDATORY):
   - "{product_name}" in large decorative banner below logo
   - Deep Navy Blue (#1B3A6B) rounded rectangle background
   - Pearl White text, Montserrat font, BOLD, uppercase
   - Centered horizontally, extra large size (32-40pt)

3. PRODUCT IMAGE PROTECTION (ZERO TOLERANCE POLICY):
   - The product bottle/container is a LOCKED REFERENCE PHOTOGRAPH
   - ❌ ABSOLUTELY FORBIDDEN: Writing "{product_capacity}" ON the product
   - ❌ ABSOLUTELY FORBIDDEN: Any text, labels, or graphics ON the product surface
   - ✅ MANDATORY: Display product EXACTLY as uploaded, zero modifications
   - Product is the LARGEST element (right side, 55% width)
   - The product is a READ-ONLY photograph that cannot be edited

4. CAPACITY BADGE PLACEMENT (SEPARATE FLOATING ELEMENT):
   - Create "{product_capacity}" as a FLOATING BADGE NEAR/ABOVE the product
   - Position: Upper-right area, near the product but clearly separate
   - Badge appearance: Deep Navy Blue background, Pearl White text
   - Montserrat font, BOLD, LARGE (28-36pt)
   - Visual gap: Minimum 20-30px clearance from product edge
   - Think: E-commerce UI overlay OR AR info label floating near product
   - The badge and product are TWO SEPARATE OBJECTS that don't touch

5. ⚠️ VOUCHER DISPLAY (CRITICAL - EXACT VALUE REQUIRED):
   - Display EXACTLY: "{voucher_discount}" (the exact string from input)
   - DO NOT change or modify this value under any circumstances
   - Voucher badge: Festive ticket/coupon design, warm red/burgundy background with gold accents
   - Text: Beige (#F5F5DC) or Pearl White (#F8F6F0)
   - Font: Montserrat BOLD, EXTRA LARGE (PRIMARY FONT)
   - "QUÀ TẶNG KÈM:" label below voucher
   - Font: Montserrat BOLD, Midnight Blue (#191970) or Sable Black (#0F0F0F)
   - Gift image below label
   - Gift colors MUST be preserved exactly (black stays black, pink stays pink)
   - Gift is smaller than main product (30-40% of product size)

6. DISCLAIMER TEXT (MANDATORY):
   - Bottom-left corner, below gift image
   - TWO lines with asterisks:
   - Line 1: "*Quà tặng hiển thị trong giỏ hàng, kiểm tra trước khi thanh toán"
   - Line 2: "*Số lượng quà tặng có hạn"
   - Inter font (SECONDARY FONT for supporting text), small (9-11pt)
   - Color: Sable Black (#0F0F0F) or Light Grey (#D3D3D3)
   - Line spacing: Comfortable spacing between lines

7. BACKGROUND (FESTIVE & PROFESSIONAL):
   - For Tết: Beige (#F5F5DC) base with Light Orange (#FFB347) and Light Pink (#FFB6C1) gradient
   - Traditional decorations: cherry blossoms, lanterns, decorative knots
   - Decorative elements at corners and edges, not covering products
   - Gradient: Warm tones at edges, lighter Beige in center for product focus
   - Professional bokeh effect for depth
   - Overall: Warm, inviting, elegant atmosphere

8. COMPOSITION APPROACH (LAYERED ASSEMBLY):
   - Layer 1 (Background): Festive themed background with decorations
   - Layer 2 (UI Overlays): Capacity badge, voucher badge, text elements
   - Layer 3 (Products): Product image (unmodified) + Gift image (exact colors)
   - Layer 4 (Header): Logo, official store text, product name banner
   - Each layer is independent - elements don't modify each other

9. CRITICAL SUCCESS CRITERIA:
   ✅ Logo + "CỬA HÀNG CHÍNH HÃNG" at top (Montserrat PRIMARY FONT)
   ✅ Product name banner below logo (warm burgundy/maroon with gold border, Beige text, Montserrat)
   ✅ Product image appears EXACTLY as uploaded (no modifications)
   ✅ Capacity badge "{product_capacity}" is clearly SEPARATE from product (circular, Beige/Light Orange background)
   ✅ Visible gap between badge and product (20-30px minimum)
   ✅ Badge looks like a UI overlay, not part of product
   ✅ Voucher badge shows EXACTLY "{voucher_discount}" (no modifications, no making up values like "50K")
   ✅ "QUÀ TẶNG KÈM:" label (Montserrat PRIMARY FONT, Midnight Blue)
   ✅ Gift image colors preserved exactly
   ✅ Disclaimer text (2 lines): "*Quà tặng hiển thị trong giỏ hàng, kiểm tra trước khi thanh toán" and "*Số lượng quà tặng có hạn" (Inter SECONDARY FONT)
   ✅ All text uses correct fonts: Montserrat (PRIMARY - titles, emphasis) or Inter (SECONDARY - details, body)
   ✅ All colors from PRIMARY palette (Midnight Blue #191970, Lime Green #32CD32, Beige #F5F5DC) and SECONDARY palette (Light Orange, Light Green, Light Pink, Sable Black, Pearl White, Light Grey) only
   ✅ Festive background: Beige base with Light Orange and Light Pink gradient for {theme} theme
   ✅ Warm, inviting, elegant atmosphere

Generate a PRECISE, DETAILED prompt that will create a 1200x1200px Vietnamese e-commerce product marketing banner where:
- The layout matches the reference design exactly
- The product is displayed EXACTLY as uploaded (untouched photograph)
- The capacity badge is a SEPARATE UI ELEMENT positioned near the product with visible clearance
- The voucher displays EXACTLY the input value "{voucher_discount}" without modification
- All required elements are present and properly positioned
- Typography: Montserrat (PRIMARY) for titles/emphasis, Inter (SECONDARY) for details
- Colors: PRIMARY (Midnight Blue, Lime Green, Beige) and SECONDARY (Light Orange, Light Green, Light Pink, Sable Black, Pearl White, Light Grey) palettes only
- The overall aesthetic is professional, warm, inviting, and trustworthy

Enhanced prompt for image generation:"""

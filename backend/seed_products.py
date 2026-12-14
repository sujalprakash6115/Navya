"""
Seed a rich product catalogue into the NAVYA MongoDB database.

Usage (from the backend folder, with venv activated and MongoDB running):

    python seed_products.py

Optional: clear existing products first by setting CLEAR_EXISTING=1

    CLEAR_EXISTING=1 python seed_products.py

Requires MONGODB_URL (and optionally DATABASE_NAME) in .env
"""

import asyncio
import os
import random
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings


def img(seed: str) -> list[str]:
    """Return a stable placeholder image URL (no external API key needed)."""
    return [f"https://picsum.photos/seed/{seed}/480/600"]


def variants(sizes: list[str], colors: list[str], stock_range=(6, 28)) -> list[dict]:
    out = []
    for color in colors:
        for size in sizes:
            out.append(
                {
                    "size": size,
                    "color": color,
                    "stock": random.randint(*stock_range),
                }
            )
    return out


# ---------------------------------------------------------------------------
# MEN (~70 products)
# ---------------------------------------------------------------------------
MEN_SIZES_TOP = ["S", "M", "L", "XL"]
MEN_SIZES_BOTTOM = ["30", "32", "34", "36"]

MEN_PRODUCTS = [
    # Shirts
    ("Classic Cotton Shirt", "Everyday cotton shirt with a clean silhouette. Soft, breathable fabric.", "Shirts", 1499, 1199, ["White", "Black", "Light Blue"]),
    ("Oxford Button-Down", "Crisp oxford cloth button-down. Smart enough for the office, easy for weekends.", "Shirts", 1799, 1499, ["White", "Sky Blue", "Pink"]),
    ("Linen Camp Collar Shirt", "Relaxed linen shirt with camp collar. Perfect for warm weather.", "Shirts", 1899, 1599, ["Ivory", "Sage", "Terracotta"]),
    ("Flannel Check Shirt", "Soft brushed flannel in classic checks. Cosy layer for cooler days.", "Shirts", 1699, None, ["Red Check", "Green Check", "Grey Check"]),
    ("Cuban Collar Shirt", "Short-sleeve Cuban collar shirt in soft cotton. Resort-ready.", "Shirts", 1399, 1099, ["White", "Black", "Mustard"]),
    ("Denim Work Shirt", "Sturdy denim shirt with chest pockets. Utility meets style.", "Shirts", 1999, 1699, ["Light Wash", "Dark Wash"]),
    ("Poplin Formal Shirt", "Smooth poplin formal shirt with a refined collar. Office essential.", "Shirts", 1599, 1299, ["White", "Light Blue", "Lavender"]),
    ("Overshirt Jacket", "Structured overshirt that works as a light jacket. Layering favourite.", "Shirts", 2299, 1899, ["Olive", "Camel", "Charcoal"]),
    # T-Shirts
    ("Essential Crew Neck Tee", "Premium cotton crew neck. A wardrobe essential in multiple colours.", "T-Shirts", 799, 649, ["White", "Black", "Navy", "Grey"]),
    ("Heavyweight Box Tee", "Thick cotton boxy tee with dropped shoulders. Modern fit.", "T-Shirts", 999, 799, ["Black", "White", "Olive"]),
    ("Striped Breton Tee", "Classic navy-and-white striped tee. Timeless casual.", "T-Shirts", 1099, 899, ["Navy Stripe", "Black Stripe"]),
    ("Long Sleeve Henley", "Soft jersey henley with button placket. Easy everyday layer.", "T-Shirts", 1199, 999, ["Grey", "Navy", "Burgundy"]),
    ("Graphic Print Tee", "Relaxed fit tee with subtle tonal graphic. Statement without the shout.", "T-Shirts", 899, 699, ["Black", "White", "Sand"]),
    ("V-Neck Cotton Tee", "Clean V-neck in fine cotton. Ideal under shirts or alone.", "T-Shirts", 749, 599, ["White", "Black", "Charcoal"]),
    ("Pocket Tee", "Classic pocket tee in mid-weight cotton. Simple and functional.", "T-Shirts", 849, 699, ["White", "Navy", "Olive"]),
    # Trousers & Chinos
    ("Slim Fit Chinos", "Tailored chinos with a modern slim fit. Casual to smart-casual.", "Trousers", 1899, 1599, ["Beige", "Navy", "Olive", "Black"]),
    ("Relaxed Tapered Trousers", "Easy tapered trousers with a soft drape. All-day comfort.", "Trousers", 2099, 1799, ["Charcoal", "Camel", "Grey"]),
    ("Pleated Wide Trousers", "Contemporary wide-leg trousers with front pleats. Elevated casual.", "Trousers", 2399, 1999, ["Black", "Stone", "Navy"]),
    ("Cargo Trousers", "Utility cargo trousers with functional pockets. Street-ready.", "Trousers", 2199, 1799, ["Olive", "Black", "Khaki"]),
    ("Drawstring Linen Pants", "Lightweight linen pants with drawstring waist. Summer staple.", "Trousers", 1799, 1499, ["Natural", "White", "Sage"]),
    ("Tailored Wool Trousers", "Refined wool-blend trousers for cooler weather and formal looks.", "Trousers", 3499, 2999, ["Charcoal", "Navy", "Black"]),
    ("Corduroy Trousers", "Soft corduroy trousers with a straight leg. Texture and warmth.", "Trousers", 2299, 1899, ["Brown", "Olive", "Navy"]),
    # Jeans
    ("Slim Dark Wash Jeans", "Classic slim jeans in deep indigo. Versatile denim essential.", "Jeans", 2199, 1799, ["Dark Indigo"]),
    ("Relaxed Light Wash Jeans", "Comfortable relaxed fit in light wash. Casual weekend denim.", "Jeans", 2099, 1699, ["Light Wash"]),
    ("Black Stretch Jeans", "Sleek black jeans with stretch for all-day ease.", "Jeans", 1999, 1599, ["Black"]),
    ("Raw Selvedge Jeans", "Premium raw denim with selvedge detail. Ages with character.", "Jeans", 3999, 3499, ["Raw Indigo"]),
    ("Tapered Mid Wash Jeans", "Modern tapered leg in medium wash. Balanced everyday jean.", "Jeans", 2299, 1899, ["Mid Wash"]),
    # Hoodies & Sweatshirts
    ("Classic Pullover Hoodie", "Soft fleece hoodie with kangaroo pocket. Everyday layer.", "Hoodies", 1899, 1499, ["Black", "Grey", "Navy", "Olive"]),
    ("Zip-Through Hoodie", "Full-zip hoodie for easy layering. Practical and clean.", "Hoodies", 1999, 1599, ["Black", "Charcoal", "Burgundy"]),
    ("Crew Neck Sweatshirt", "Heavyweight crew sweatshirt. Minimal branding, maximum comfort.", "Hoodies", 1699, 1399, ["Grey", "Navy", "Sand"]),
    ("Oversized Hoodie", "Roomy oversized hoodie with dropped shoulders. Contemporary fit.", "Hoodies", 2199, 1799, ["Black", "Stone", "Olive"]),
    # Jackets
    ("Denim Trucker Jacket", "Iconic denim trucker. Layer over anything.", "Jackets", 2999, 2499, ["Light Blue", "Dark Blue"]),
    ("Bomber Jacket", "Classic bomber with ribbed cuffs and hem. Street and casual.", "Jackets", 3499, 2999, ["Black", "Olive", "Navy"]),
    ("Lightweight Harrington", "Unlined Harrington jacket. Spring and autumn essential.", "Jackets", 2799, 2299, ["Beige", "Navy", "Black"]),
    ("Quilted Gilet", "Lightweight quilted gilet. Extra warmth without bulk.", "Jackets", 2499, 1999, ["Black", "Olive", "Navy"]),
    ("Wool Overcoat", "Long wool-blend overcoat. Winter statement piece.", "Jackets", 6999, 5999, ["Camel", "Charcoal", "Navy"]),
    ("Rain Shell Jacket", "Packable water-resistant shell. Practical for unpredictable weather.", "Jackets", 3299, 2799, ["Black", "Olive"]),
    # Shorts
    ("Chino Shorts", "Tailored chino shorts above the knee. Smart-casual summer.", "Shorts", 1299, 999, ["Beige", "Navy", "Olive"]),
    ("Linen Drawstring Shorts", "Breathable linen shorts with relaxed fit.", "Shorts", 1199, 899, ["Natural", "White", "Sage"]),
    ("Denim Shorts", "Classic denim shorts. Easy weekend staple.", "Shorts", 1399, 1099, ["Light Wash", "Mid Wash"]),
    # Knitwear
    ("Merino Crew Sweater", "Fine merino crew neck. Soft, warm, refined.", "Knitwear", 2999, 2499, ["Navy", "Grey", "Burgundy", "Black"]),
    ("Cable Knit Sweater", "Chunky cable knit for cooler days. Textured classic.", "Knitwear", 2799, 2299, ["Cream", "Grey", "Navy"]),
    ("Roll Neck Knit", "Sleek roll neck in soft knit. Layer under jackets.", "Knitwear", 2599, 2199, ["Black", "Camel", "Charcoal"]),
    ("Cardigan", "Open-front cardigan with button detail. Easy layering.", "Knitwear", 2499, 1999, ["Grey", "Navy", "Olive"]),
    # More variety
    ("Polo Shirt", "Classic pique polo. Smart casual essential.", "T-Shirts", 1299, 999, ["White", "Navy", "Black", "Burgundy"]),
    ("Performance Training Tee", "Moisture-wicking training tee. Gym and active days.", "T-Shirts", 999, 799, ["Black", "Grey", "Navy"]),
    ("Track Pants", "Tapered track pants with zip pockets. Athleisure staple.", "Trousers", 1799, 1499, ["Black", "Navy", "Grey"]),
    ("Joggers", "Soft fleece joggers with cuffed hem. Weekend comfort.", "Trousers", 1599, 1299, ["Grey", "Black", "Olive"]),
    ("Chambray Shirt", "Lightweight chambray shirt. Softens with every wash.", "Shirts", 1699, 1399, ["Light Blue", "Indigo"]),
    ("Utility Shirt Jacket", "Hybrid shirt-jacket with multiple pockets. Functional style.", "Jackets", 2699, 2299, ["Olive", "Khaki", "Black"]),
    ("Puffer Jacket", "Warm puffer with stand collar. Cold-weather essential.", "Jackets", 4499, 3799, ["Black", "Navy", "Olive"]),
    ("Suede-Look Bomber", "Soft suede-look bomber. Elevated casual jacket.", "Jackets", 3999, 3399, ["Tan", "Brown", "Black"]),
    ("Printed Resort Shirt", "Short-sleeve resort shirt with subtle print. Vacation mode.", "Shirts", 1499, 1199, ["Palm Print", "Geometric"]),
    ("Stretch Formal Trousers", "Comfort stretch formal trousers. All-day office wear.", "Trousers", 2499, 2099, ["Black", "Charcoal", "Navy"]),
    ("Ribbed Tank", "Fitted ribbed tank. Layer or wear alone.", "T-Shirts", 699, 549, ["White", "Black", "Grey"]),
    ("Half-Zip Sweat", "Half-zip sweatshirt. Easy on-and-off layer.", "Hoodies", 1899, 1599, ["Navy", "Grey", "Black"]),
    ("Wool Blend Blazer", "Unstructured blazer in wool blend. Smart without the stiffness.", "Jackets", 5999, 4999, ["Navy", "Charcoal", "Camel"]),
    ("Seersucker Shirt", "Cool seersucker shirt. Summer formal and casual.", "Shirts", 1599, 1299, ["Blue Stripe", "White"]),
    ("Cargo Shorts", "Utility cargo shorts with multiple pockets.", "Shorts", 1499, 1199, ["Khaki", "Olive", "Black"]),
    ("Quilted Shirt Jacket", "Lightweight quilted overshirt. Transitional layer.", "Jackets", 2899, 2399, ["Black", "Olive", "Navy"]),
    ("Textured Knit Polo", "Knit polo with subtle texture. Elevated casual.", "T-Shirts", 1599, 1299, ["Navy", "Cream", "Black"]),
    ("Wide Leg Denim", "Contemporary wide-leg jeans. Modern silhouette.", "Jeans", 2499, 2099, ["Mid Wash", "Black"]),
    ("Fleece Shacket", "Soft fleece shirt-jacket hybrid. Cosy and versatile.", "Jackets", 2399, 1999, ["Camel", "Grey", "Olive"]),
    ("Linen Blend Blazer", "Unlined linen-blend blazer. Warm-weather smart.", "Jackets", 4499, 3799, ["Natural", "Navy", "Olive"]),
    ("Ribbed Beanie", "Soft ribbed beanie. Winter accessory.", "Accessories", 499, 399, ["Black", "Grey", "Navy"]),
    ("Leather Belt", "Classic leather belt with minimal buckle.", "Accessories", 1299, 999, ["Black", "Brown"]),
    ("Canvas Tote", "Sturdy canvas tote with NAVYA branding.", "Accessories", 899, 699, ["Natural", "Black"]),
    ("Wool Scarf", "Soft wool scarf. Extra warmth and style.", "Accessories", 1499, 1199, ["Grey", "Camel", "Navy"]),
    ("Baseball Cap", "Clean cotton baseball cap.", "Accessories", 699, 549, ["Black", "Navy", "Khaki"]),
    ("Crew Socks Pack", "Pack of three cotton crew socks.", "Accessories", 599, 449, ["Multi"]),
]

# ---------------------------------------------------------------------------
# WOMEN (~70 products)
# ---------------------------------------------------------------------------
WOMEN_SIZES = ["XS", "S", "M", "L", "XL"]

WOMEN_PRODUCTS = [
    ("Oversized Linen Shirt", "Relaxed oversized linen shirt. Lightweight and airy.", "Shirts", 1699, 1399, ["Ivory", "Sage", "White"]),
    ("Classic White Shirt", "Crisp white cotton shirt. Timeless wardrobe staple.", "Shirts", 1499, 1199, ["White"]),
    ("Silk-Blend Blouse", "Soft silk-blend blouse with subtle sheen. Elevated everyday.", "Shirts", 2499, 1999, ["Ivory", "Blush", "Black"]),
    ("Puff Sleeve Blouse", "Romantic puff sleeve blouse. Soft and feminine.", "Shirts", 1799, 1499, ["White", "Blush", "Sage"]),
    ("Striped Breton Top", "Classic Breton stripe top. Casual French-inspired.", "Tops", 1299, 999, ["Navy Stripe", "Black Stripe"]),
    ("Wrap Blouse", "Flattering wrap blouse with tie detail.", "Shirts", 1899, 1599, ["Black", "Burgundy", "Emerald"]),
    ("Cropped Poplin Shirt", "Modern cropped poplin shirt. Pair with high-rise bottoms.", "Shirts", 1399, 1099, ["White", "Light Blue", "Pink"]),
    ("Soft Ribbed Tank", "Fine rib tank. Layering essential.", "Tops", 699, 549, ["White", "Black", "Ivory", "Sage"]),
    ("Oversized Graphic Tee", "Relaxed graphic tee. Easy weekend wear.", "T-Shirts", 899, 699, ["White", "Black", "Sand"]),
    ("Bodysuit", "Smooth stretch bodysuit. Clean base layer.", "Tops", 1199, 999, ["Black", "Nude", "White"]),
    ("Peplum Top", "Structured peplum top. Soft structure and shape.", "Tops", 1599, 1299, ["Black", "White", "Blush"]),
    ("Camisole", "Silk-feel camisole with adjustable straps.", "Tops", 999, 799, ["Black", "Ivory", "Blush"]),
    ("Long Sleeve Crew Top", "Soft jersey long sleeve. Everyday basic.", "Tops", 999, 799, ["Black", "White", "Grey", "Navy"]),
    ("Halter Neck Top", "Sleek halter top. Evening or elevated day.", "Tops", 1299, 999, ["Black", "White", "Red"]),
    ("Midi Shirt Dress", "Classic shirt dress in soft cotton. Effortless one-piece.", "Dresses", 2499, 1999, ["White", "Sage", "Navy"]),
    ("Slip Dress", "Bias-cut slip dress. Elegant and simple.", "Dresses", 2799, 2299, ["Black", "Champagne", "Burgundy"]),
    ("Wrap Midi Dress", "Flattering wrap midi. Day to evening versatility.", "Dresses", 2999, 2499, ["Black", "Emerald", "Navy"]),
    ("Linen Sundress", "Light linen sundress with adjustable straps.", "Dresses", 2199, 1799, ["Natural", "White", "Sage"]),
    ("Knit Bodycon Dress", "Soft knit bodycon. Comfortable and figure-skimming.", "Dresses", 1899, 1599, ["Black", "Camel", "Burgundy"]),
    ("Tiered Maxi Dress", "Flowing tiered maxi. Boho-inspired ease.", "Dresses", 2699, 2199, ["Ivory", "Sage", "Terracotta"]),
    ("Blazer Dress", "Structured blazer dress. Power and polish.", "Dresses", 3499, 2999, ["Black", "Navy", "Camel"]),
    ("Smocked Midi Dress", "Comfortable smocked midi with soft gathers.", "Dresses", 2299, 1899, ["Blush", "Sage", "White"]),
    ("High-Rise Wide Leg Trousers", "Flowy wide-leg trousers with high rise. Elegant everyday.", "Trousers", 2199, 1799, ["Black", "Cream", "Camel"]),
    ("Tailored Cigarette Pants", "Sleek cigarette pants. Sharp and modern.", "Trousers", 2099, 1699, ["Black", "Navy", "Charcoal"]),
    ("Paperbag Waist Trousers", "Paperbag waist with self-tie. Soft structure.", "Trousers", 1999, 1599, ["Olive", "Camel", "Black"]),
    ("Linen Wide Pants", "Breathable linen wide-leg pants. Summer essential.", "Trousers", 1899, 1499, ["Natural", "White", "Sage"]),
    ("Cargo Pants", "Utility cargo pants with a feminine cut.", "Trousers", 2299, 1899, ["Khaki", "Black", "Olive"]),
    ("Culottes", "Midi-length culottes. Easy and elegant.", "Trousers", 1799, 1499, ["Black", "Navy", "Stone"]),
    ("High-Rise Straight Jeans", "Classic high-rise straight leg. Timeless denim.", "Jeans", 2299, 1899, ["Mid Wash", "Dark Wash"]),
    ("Wide Leg Jeans", "Contemporary wide-leg denim. Modern silhouette.", "Jeans", 2499, 2099, ["Light Wash", "Black"]),
    ("Skinny Stretch Jeans", "Comfort stretch skinny. All-day ease.", "Jeans", 1999, 1599, ["Black", "Dark Indigo"]),
    ("Mom Jeans", "Relaxed mom jean with light distressing.", "Jeans", 2199, 1799, ["Light Wash", "Mid Wash"]),
    ("Black Denim Skirt", "High-rise black denim mini. Versatile staple.", "Skirts", 1699, 1399, ["Black"]),
    ("Pleated Midi Skirt", "Softly pleated midi. Movement and elegance.", "Skirts", 1899, 1599, ["Black", "Camel", "Burgundy"]),
    ("Satin Slip Skirt", "Bias satin slip skirt. Evening-ready.", "Skirts", 1999, 1699, ["Champagne", "Black", "Emerald"]),
    ("A-Line Midi Skirt", "Classic A-line midi. Flattering for all.", "Skirts", 1799, 1499, ["Navy", "Black", "Stone"]),
    ("Leather-Look Mini", "Sleek faux leather mini. Edgy essential.", "Skirts", 1899, 1499, ["Black"]),
    ("Soft Knit Cardigan", "Cosy open-front cardigan. Layer over tees or dresses.", "Knitwear", 1999, None, ["Camel", "Grey", "Ivory"]),
    ("Cashmere-Feel Crew", "Ultra-soft crew neck sweater.", "Knitwear", 2799, 2299, ["Ivory", "Blush", "Grey", "Black"]),
    ("Ribbed Turtleneck", "Fine rib turtleneck. Layering favourite.", "Knitwear", 1899, 1599, ["Black", "Ivory", "Camel"]),
    ("Oversized Cardigan", "Chunky oversized cardigan. Cocoon comfort.", "Knitwear", 2499, 1999, ["Camel", "Grey", "Olive"]),
    ("V-Neck Knit Top", "Soft V-neck knit. Easy and flattering.", "Knitwear", 1599, 1299, ["Black", "Ivory", "Sage"]),
    ("Oversized Blazer", "Relaxed oversized blazer. Instant polish.", "Jackets", 3999, 3399, ["Black", "Camel", "Navy"]),
    ("Denim Jacket", "Classic denim jacket. Layer over everything.", "Jackets", 2799, 2299, ["Light Blue", "Dark Blue"]),
    ("Trench Coat", "Timeless trench with belt. Transitional essential.", "Jackets", 5499, 4699, ["Beige", "Black", "Navy"]),
    ("Faux Fur Coat", "Plush faux fur coat. Statement winter piece.", "Jackets", 4999, 4199, ["Cream", "Camel", "Black"]),
    ("Leather-Look Biker", "Classic biker jacket in soft faux leather.", "Jackets", 3499, 2899, ["Black"]),
    ("Quilted Jacket", "Lightweight quilted jacket. Practical warmth.", "Jackets", 2999, 2499, ["Black", "Olive", "Navy"]),
    ("Cropped Blazer", "Modern cropped blazer. Sharp proportions.", "Jackets", 3299, 2799, ["Black", "Ivory", "Pink"]),
    ("Jumpsuit", "Utility jumpsuit with belt. One-and-done outfit.", "Dresses", 2999, 2499, ["Black", "Olive", "Navy"]),
    ("Co-ord Set Top", "Matching co-ord top. Pair with the bottom or mix.", "Tops", 1499, 1199, ["Sage", "Blush", "Ivory"]),
    ("Co-ord Set Pants", "Matching co-ord wide pants.", "Trousers", 1799, 1499, ["Sage", "Blush", "Ivory"]),
    ("Belted Shirt Dress", "Midi shirt dress with self-belt. Effortless.", "Dresses", 2399, 1999, ["White", "Stripe", "Sage"]),
    ("Fleece Zip Hoodie", "Soft fleece zip hoodie. Casual layer.", "Hoodies", 1899, 1499, ["Grey", "Black", "Blush"]),
    ("Cropped Hoodie", "Modern cropped hoodie. Pair with high-rise.", "Hoodies", 1699, 1399, ["Black", "Grey", "Sage"]),
    ("Wide Leg Jeans Dark", "Dark wash wide-leg jeans. Elongating silhouette.", "Jeans", 2399, 1999, ["Dark Wash"]),
    ("Paperbag Shorts", "Paperbag waist shorts. Soft summer style.", "Shorts", 1299, 999, ["Beige", "White", "Sage"]),
    ("Linen Shorts", "Breathable linen shorts. Hot weather essential.", "Shorts", 1199, 899, ["Natural", "White", "Olive"]),
    ("Denim Shorts", "Classic denim shorts with raw hem.", "Shorts", 1399, 1099, ["Light Wash", "Mid Wash"]),
    ("Silk Scarf", "Lightweight silk-feel scarf. Elevate any look.", "Accessories", 899, 699, ["Print A", "Print B", "Solid"]),
    ("Leather Tote", "Structured leather-look tote. Everyday bag.", "Accessories", 2499, 1999, ["Black", "Tan", "Burgundy"]),
    ("Wide Belt", "Statement wide belt. Define the waist.", "Accessories", 999, 799, ["Black", "Tan"]),
    ("Wool Blend Coat", "Warm wool-blend coat. Winter essential.", "Jackets", 6499, 5499, ["Camel", "Black", "Grey"]),
    ("Ribbed Midi Skirt", "Stretch ribbed midi skirt. Comfort and shape.", "Skirts", 1499, 1199, ["Black", "Camel", "Grey"]),
    ("Satin Camisole Set", "Matching satin cami and shorts set. Lounge to sleep.", "Loungewear", 1899, 1499, ["Champagne", "Black", "Blush"]),
    ("Yoga Leggings", "High-rise performance leggings. Studio to street.", "Activewear", 1499, 1199, ["Black", "Navy", "Grey"]),
    ("Sports Bra", "Supportive sports bra with soft straps.", "Activewear", 999, 799, ["Black", "White", "Sage"]),
]

# ---------------------------------------------------------------------------
# KIDS (~60 products)
# ---------------------------------------------------------------------------
KIDS_SIZES = ["2-3Y", "4-5Y", "6-7Y", "8-9Y", "10-11Y"]

KIDS_PRODUCTS = [
    ("Kids Graphic Tee", "Playful cotton graphic tee. Soft and easy.", "T-Shirts", 699, 549, ["Blue", "Yellow", "Red"]),
    ("Kids Basic Crew Tee", "Everyday cotton crew tee. Wardrobe essential.", "T-Shirts", 549, 429, ["White", "Navy", "Grey", "Pink"]),
    ("Kids Striped Tee", "Classic striped tee for kids. Bright and cheerful.", "T-Shirts", 649, 499, ["Navy Stripe", "Red Stripe"]),
    ("Kids Long Sleeve Tee", "Soft long sleeve tee for cooler days.", "T-Shirts", 699, 549, ["Navy", "Grey", "White", "Pink"]),
    ("Kids Polo Shirt", "Smart cotton polo. School and play.", "T-Shirts", 799, 649, ["Navy", "White", "Red"]),
    ("Kids Hoodie", "Cosy fleece hoodie with front pocket.", "Hoodies", 999, 799, ["Navy", "Grey", "Red", "Pink"]),
    ("Kids Zip Hoodie", "Full-zip hoodie for easy on and off.", "Hoodies", 1099, 899, ["Black", "Navy", "Grey"]),
    ("Kids Sweatshirt", "Soft crew sweatshirt. Everyday comfort.", "Hoodies", 899, 699, ["Grey", "Navy", "Pink", "Green"]),
    ("Kids Denim Jacket", "Classic denim jacket. Durable and stylish.", "Jackets", 1299, 999, ["Light Blue", "Dark Blue"]),
    ("Kids Puffer Jacket", "Warm lightweight puffer. Cold-weather essential.", "Jackets", 1599, 1299, ["Navy", "Red", "Black"]),
    ("Kids Rain Jacket", "Waterproof rain jacket with hood.", "Jackets", 1399, 1099, ["Yellow", "Blue", "Pink"]),
    ("Kids Bomber Jacket", "Fun bomber style jacket. Street-ready for kids.", "Jackets", 1199, 949, ["Navy", "Black", "Olive"]),
    ("Kids Chino Pants", "Soft chino pants. Smart enough for school.", "Trousers", 899, 699, ["Beige", "Navy", "Khaki"]),
    ("Kids Jogger Pants", "Comfortable joggers with cuffs. Play-ready.", "Trousers", 799, 649, ["Grey", "Navy", "Black"]),
    ("Kids Cargo Pants", "Utility cargo pants with pockets for treasures.", "Trousers", 999, 799, ["Khaki", "Olive", "Navy"]),
    ("Kids Denim Jeans", "Stretch denim jeans. Durable everyday wear.", "Jeans", 999, 799, ["Mid Wash", "Light Wash"]),
    ("Kids Black Jeans", "Classic black jeans for kids.", "Jeans", 999, 799, ["Black"]),
    ("Kids Shorts", "Cotton shorts for warm days.", "Shorts", 599, 449, ["Navy", "Khaki", "Blue"]),
    ("Kids Denim Shorts", "Classic denim shorts.", "Shorts", 699, 549, ["Light Wash", "Mid Wash"]),
    ("Kids Jersey Shorts", "Soft jersey shorts. Super comfortable.", "Shorts", 549, 429, ["Grey", "Navy", "Black"]),
    ("Kids Shirt Dress", "Cute shirt dress for girls. Easy and pretty.", "Dresses", 1099, 899, ["Floral", "Stripe", "Solid"]),
    ("Kids Sundress", "Light sundress with adjustable straps.", "Dresses", 999, 799, ["Yellow", "Pink", "White"]),
    ("Kids Party Dress", "Special occasion dress with soft tulle overlay.", "Dresses", 1499, 1199, ["Pink", "Ivory", "Blue"]),
    ("Kids Knit Dress", "Soft knit dress for everyday.", "Dresses", 899, 699, ["Navy", "Grey", "Pink"]),
    ("Kids Skirt", "A-line cotton skirt. Easy to wear.", "Skirts", 699, 549, ["Navy", "Pink", "Floral"]),
    ("Kids Leggings", "Soft stretch leggings. Everyday essential.", "Bottoms", 549, 429, ["Black", "Grey", "Navy", "Pink"]),
    ("Kids Tracksuit Set", "Matching hoodie and jogger set.", "Sets", 1599, 1299, ["Navy", "Grey", "Black"]),
    ("Kids Pyjama Set", "Soft cotton pyjama set. Sleep and lounge.", "Loungewear", 899, 699, ["Stripe", "Print", "Solid"]),
    ("Kids Rain Boots", "Colourful waterproof rain boots.", "Footwear", 999, 799, ["Yellow", "Blue", "Pink"]),
    ("Kids Sneakers", "Comfortable everyday sneakers.", "Footwear", 1299, 999, ["White", "Black", "Navy"]),
    ("Kids Cap", "Adjustable cotton baseball cap.", "Accessories", 399, 299, ["Navy", "Red", "Black"]),
    ("Kids Beanie", "Soft knit beanie for cold days.", "Accessories", 349, 249, ["Navy", "Grey", "Pink", "Red"]),
    ("Kids Backpack", "Durable kids backpack for school and adventures.", "Accessories", 1199, 949, ["Blue", "Pink", "Green"]),
    ("Kids Scarf", "Soft knit scarf.", "Accessories", 449, 349, ["Navy", "Grey", "Red"]),
    ("Kids Cardigan", "Button-up cardigan. Easy layer.", "Knitwear", 899, 699, ["Navy", "Grey", "Pink", "Cream"]),
    ("Kids Sweater", "Cosy crew neck sweater.", "Knitwear", 999, 799, ["Navy", "Red", "Grey", "Green"]),
    ("Kids Gilet", "Lightweight padded gilet.", "Jackets", 999, 799, ["Navy", "Black", "Red"]),
    ("Kids Overalls", "Classic denim overalls. Fun and practical.", "Bottoms", 1299, 999, ["Light Blue", "Dark Blue"]),
    ("Kids Printed Tee Pack", "Pack of 2 printed tees.", "T-Shirts", 999, 799, ["Multi"]),
    ("Kids Fleece Pants", "Soft fleece pants for lounging.", "Loungewear", 699, 549, ["Grey", "Navy", "Pink"]),
    ("Kids Swim Shorts", "Quick-dry swim shorts.", "Swimwear", 699, 549, ["Blue", "Navy", "Print"]),
    ("Kids Swimsuit", "One-piece swimsuit with UV protection.", "Swimwear", 899, 699, ["Pink", "Blue", "Print"]),
    ("Kids Shirt", "Button-up cotton shirt for smart occasions.", "Shirts", 799, 649, ["White", "Light Blue", "Check"]),
    ("Kids Blazer", "Smart kids blazer for special occasions.", "Jackets", 1799, 1499, ["Navy", "Black"]),
    ("Kids Formal Trousers", "Smart formal trousers.", "Trousers", 999, 799, ["Black", "Navy", "Grey"]),
    ("Kids Tutu Skirt", "Fun tulle tutu skirt.", "Skirts", 799, 649, ["Pink", "White", "Purple"]),
    ("Kids Romper", "Easy one-piece romper for little ones.", "Sets", 899, 699, ["Stripe", "Print", "Solid"]),
    ("Kids Dungarees", "Soft cord or denim dungarees.", "Bottoms", 1199, 949, ["Denim", "Cord"]),
    ("Kids Windbreaker", "Lightweight windbreaker with packable hood.", "Jackets", 1099, 899, ["Blue", "Red", "Yellow"]),
    ("Kids Thermal Set", "Warm thermal top and bottom set.", "Loungewear", 999, 799, ["White", "Grey"]),
    ("Kids Socks Pack", "Pack of 5 colourful kids socks.", "Accessories", 449, 349, ["Multi"]),
    ("Kids Gloves", "Soft knit gloves.", "Accessories", 399, 299, ["Navy", "Grey", "Pink"]),
    ("Kids Belt", "Adjustable kids belt.", "Accessories", 349, 249, ["Black", "Brown"]),
    ("Kids Crossbody Bag", "Small crossbody for little adventures.", "Accessories", 699, 549, ["Pink", "Blue", "Black"]),
    ("Kids Sandals", "Comfortable summer sandals.", "Footwear", 799, 649, ["Pink", "Blue", "Black"]),
    ("Kids Slippers", "Cosy indoor slippers.", "Footwear", 599, 449, ["Grey", "Pink", "Navy"]),
    ("Kids Winter Coat", "Warm winter coat with hood.", "Jackets", 1999, 1599, ["Navy", "Red", "Pink"]),
    ("Kids Fleece Jacket", "Soft fleece zip jacket.", "Jackets", 999, 799, ["Grey", "Navy", "Pink"]),
]


def build_products():
    products = []
    random.seed(42)  # reproducible stock numbers

    def add(items, gender, size_list):
        for i, item in enumerate(items):
            name, desc, category, price, discount, colors = item
            seed = f"{gender.lower()}-{category.lower()}-{i}-{name[:16].replace(' ', '').lower()}"
            products.append(
                {
                    "name": name,
                    "description": desc,
                    "brand": "NAVYA",
                    "category": category,
                    "gender": gender,
                    "price": float(price),
                    "discountPrice": float(discount) if discount is not None else None,
                    "images": img(seed),
                    "variants": variants(size_list, colors),
                    "isActive": True,
                }
            )

    add(MEN_PRODUCTS, "Men", MEN_SIZES_TOP)
    # Fix bottom sizes for men
    for p in products:
        if p["gender"] == "Men" and p["category"] in ("Trousers", "Jeans", "Shorts"):
            colors = list({v["color"] for v in p["variants"]})
            p["variants"] = variants(MEN_SIZES_BOTTOM, colors)

    add(WOMEN_PRODUCTS, "Women", WOMEN_SIZES)
    add(KIDS_PRODUCTS, "Kids", KIDS_SIZES)

    return products


async def seed():
    client = AsyncIOMotorClient(settings.mongodb_url)
    db = client[settings.database_name]
    collection = db["products"]

    clear = os.environ.get("CLEAR_EXISTING", "0") == "1"
    if clear:
        deleted = await collection.delete_many({})
        print(f"Cleared {deleted.deleted_count} existing products.")

    sample = build_products()
    now = datetime.now(timezone.utc)
    docs = []
    for item in sample:
        doc = dict(item)
        doc["createdAt"] = now
        doc["updatedAt"] = now
        docs.append(doc)

    existing = await collection.count_documents({"isActive": True})
    if existing >= 100 and not clear:
        print(
            f"Catalogue already has {existing} active products. "
            "Set CLEAR_EXISTING=1 to wipe and re-seed, or delete the collection manually."
        )
        client.close()
        return

    result = await collection.insert_many(docs)
    counts = {"Men": 0, "Women": 0, "Kids": 0}
    for d in docs:
        counts[d["gender"]] = counts.get(d["gender"], 0) + 1

    print(f"Inserted {len(result.inserted_ids)} products into '{settings.database_name}.products'")
    print(f"  Men: {counts['Men']}  |  Women: {counts['Women']}  |  Kids: {counts['Kids']}")
    client.close()


if __name__ == "__main__":
    asyncio.run(seed())

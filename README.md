# Kim AI (`kim.cc`) — Home Page Redesign

Local interactive build of the redesigned `kim.cc` homepage.

## Run Locally

```bash
python3 serve.py
```

Then open **http://127.0.0.1:8765/** in your browser.

---

## Why I made these changes

I redesigned this page for e-commerce support leads and founders evaluating Kim AI, with one clear goal: help them understand the product quickly and request a demo.

### Above-the-fold Hero & Brand Strip
- **Problem:** On 1440px and smaller laptop screens, the hero and brand strip left excess whitespace or clipped the logos at the fold, delaying social proof.
- **What I changed:** Sized the hero and "Trusted by 200+ Shopify Brands" band to fit one full viewport (`100svh`), centered the heading, made "Trusted by" bold red (`#ef4444`), and scaled the brand ticker 20% larger.
- **Why it works:** Visitors immediately see the value proposition, the primary "Book a Free Demo" CTA, and recognizable Shopify brands in the first screen without scrolling.

### Customer Proof Bento ("Real brands. Real results")
- **Problem:** The original 2-column layout stretched past one screen height, cutting off customer proof cards mid-scroll.
- **What I changed:** Rebuilt the 5 cards into a 3×2 bento grid fitting within `100svh`, with the dark Anemos quote spanning two rows and the "See all customer stories" CTA aligned beside the heading.
- **Why it works:** Support leads can scan every metric and quote in a single glance, reinforcing trust before moving down the page.

### New Interactive Behaviors & Components
The existing system lacked idle progression and comfortable inspection controls, so I built three lightweight additions using the system's existing surfaces, spacing, and motion language:
- **Sentinel Idle Auto-Scroll (`#ss-track`):** Visitors pausing on the Sentinel section missed the 4-step workflow unless they kept scrolling. I built a `requestAnimationFrame` controller that advances the workflow after 1.2s of idle time and pauses immediately on any wheel, touch, pointer, or keyboard input.
- **Synced Hover-Pause Tickers:** Added `:has(> .animate-belt:hover)` rules so hovering anywhere on a ticker freezes both tracks in sync, letting visitors read stats or brand logos cleanly.
- **Smoother Button & Scroll Transitions:** Replaced abrupt `0.15s` button hovers with a `0.4s` ease-out curve and ensured scroll-triggered underlines and step reveals run reliably.

### Reused Design System Tokens & Components
- **Typography & Palette:** Reused Lora display headings, Inter/Manrope UI text, and the existing cocoa, cream, midnight, and orange (`#f97316`) tokens.
- **Components:** Reused the `rounded-full` pill CTAs, `.animate-belt` marquees, `.ps-track` underline reveal, and `#ss-track` Sentinel workflow.

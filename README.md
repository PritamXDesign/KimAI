# Kim AI (`kim.cc`) — Home Page Redesign

Redesigned, interactive build of the `kim.cc` homepage, published on GitHub Pages and exported to Figma.

- **Live Preview:** https://pritamxdesign.github.io/KimAI/
- **Figma Design File (Editable Layers + Motion):** https://www.figma.com/design/dwlqlfI8RVJm4q86K8rlZO?node-id=25-2
- **Figma Make File (Interactive Code):** https://www.figma.com/make/Cm9KLNXGLBDOTPNVxzY3CV

## Run Locally

```bash
python3 serve.py
```

Then open **http://127.0.0.1:8765/** in your browser.

---

## Why I made these changes

I redesigned the live `kim.cc` homepage for e-commerce support leads and founders evaluating Kim AI, with one goal: help visitors understand the value quickly and request a demo.

### Above-the-Fold Hero & Brand Strip
- **Problem:** On the live site, the hero and "Trusted by 200+ Shopify Brands" strip didn't adapt to a single viewport height, leaving excess whitespace or clipping logos at the fold—and mobile hid the ticker behind a tall 3×4 grid.
- **What I changed:** Sized the hero (`calc(100svh - 143px)`) and brand strip (`146.58px`) to fill `100svh` across desktop, laptop, and mobile; centered the heading; made **"Trusted by"** bold red (`#ef4444`); and scaled the brand ticker 20% larger.
- **Why it works:** Visitors immediately see the headline, primary **"Book a Free Demo"** CTA, and recognizable Shopify brands in the first screen without scrolling.

### Customer Proof Bento ("Real brands. Real results")
- **Problem:** On the live site, the 2-column layout stretched past one screen height, cutting off customer proof cards mid-scroll.
- **What I changed:** Rebuilt the 5 cards into a 3×2 bento grid fitting within `100svh`, with the dark Anemos quote spanning two rows and **"See all customer stories"** aligned beside the heading.
- **Why it works:** Support leads can scan every metric and quote in a single glance before moving down the page.

### New Interactive Behaviors
The live page lacked idle progression and inspection controls, so I built three additions using the existing motion and styling system:
- **Smooth Sentinel Auto-Scroll (`#ss-track`):** Visitors pausing at the opening photo missed the 4-step workflow unless they kept scrolling. I built a `requestAnimationFrame` controller with a `600ms` ease-in ramp (`70 px/s`) that advances after `1.2s` idle and pauses immediately on any wheel, touch, pointer, or key input.
- **Hover-Pause Tickers:** Added `:has(> .animate-belt:hover)` rules so hovering freezes both tracks in sync, letting visitors read stats or brand logos cleanly.
- **Smoother Button Hovers:** Slowed button transitions from `0.15s` to `0.4s` (`cubic-bezier(0.22, 1, 0.36, 1)`) for a calmer, more deliberate feel.

### Reused Design System Tokens & Components
- **Tokens:** Lora display headings, Inter/Manrope UI text, and the cocoa, cream, midnight, and orange (`#f97316`) palette.
- **Components:** `rounded-full` pill CTAs, `.animate-belt` marquees, `.ps-track` underline reveal, and `#ss-track` Sentinel workflow.

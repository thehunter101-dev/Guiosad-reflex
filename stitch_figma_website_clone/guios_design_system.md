---
name: "GUIOS — FLOSS Decision Intelligence"
description: "Enterprise decision-intelligence design system pairing an authoritative deep-navy brand anchor with crisp, high-clarity light surfaces and royal-blue primary actions."
---

## Overview

GUIOS is a FLOSS (Free/Libre and Open Source Software) decision-intelligence platform designed for technical leaders, IT architects, and public-sector or enterprise evaluators. The visual language is **Corporate / Modern**: authoritative, methodical, and calm. A deep-navy brand panel anchors the experience with trust and analytical rigor, while the interactive workspace uses crisp off-white surfaces, pure white elevated cards, and vibrant royal-blue primary actions to keep complex evaluations effortless to scan.

## Colors

The palette pairs a deep-navy brand anchor (`brand-navy` / `brand-navy-deep`) with a vibrant royal-blue primary action (`primary` / `primary-container`) and cool slate neutrals. Light mode is the default polarity for all workspace and authentication surfaces.

- **Brand Navy (`brand-navy`, `brand-navy-deep`):** Used for the left split-screen brand panel gradient and executive focal anchors. Paired with `on-brand-navy` (`#FFFFFF`) and `on-brand-navy-muted` (`#CBD5E1`).
- **Primary (`primary`, `primary-container`):** Royal blue (`#0044BC` / `#1D5CE5`) reserved for primary CTAs, active links, and focus rings.
- **Surfaces:** Cool off-white canvas (`surface: #F8FAFC`) supporting pure white cards (`surface-container-lowest: #FFFFFF`) and subtle input borders (`outline-variant: #E2E8F0`).

```yaml
colors:
  brand-navy: "#0F2764"
  brand-navy-deep: "#081740"
  on-brand-navy: "#FFFFFF"
  on-brand-navy-muted: "#CBD5E1"
  light:
    primary: "#0044BC"
    on-primary: "#FFFFFF"
    primary-container: "#1D5CE5"
    on-primary-container: "#FFFFFF"
    secondary: "#4B5C94"
    on-secondary: "#FFFFFF"
    secondary-container: "#EFF4FF"
    on-secondary-container: "#1E3A8A"
    error: "#BF0715"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000B"
    success: "#15803D"
    on-success: "#FFFFFF"
    success-container: "#DCFCE7"
    on-success-container: "#166534"
    warning-container: "#FEFCE8"
    on-warning-container: "#854D0E"
    background: "#F4F6FA"
    on-background: "#0F172A"
    surface: "#F4F6FA"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F8FAFC"
    surface-container: "#EFF4FF"
    surface-container-high: "#E2E8F0"
    on-surface: "#0F172A"
    on-surface-variant: "#475569"
    outline: "#94A3B8"
    outline-variant: "#E2E8F0"
  dark:
    primary: "#B4C5FF"
    on-primary: "#002979"
    primary-container: "#1D5CE5"
    on-primary-container: "#E1E5FF"
    secondary: "#B5C4FF"
    on-secondary: "#1A2D63"
    secondary-container: "#32447B"
    on-secondary-container: "#DBE1FF"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000B"
    on-error-container: "#FFDAD6"
    background: "#031427"
    on-background: "#D3E4FE"
    surface: "#031427"
    surface-container-lowest: "#000F21"
    surface-container-low: "#0B1C30"
    surface-container: "#102034"
    surface-container-high: "#1B2B3F"
    on-surface: "#D3E4FE"
    on-surface-variant: "#94A3B8"
    outline: "#64748B"
    outline-variant: "#1E293B"
```

## Typography

**DM Sans** serves as the unified geometric sans-serif across headlines and body copy, delivering crisp legibility for Spanish-language technical copy and executive metrics. **DM Mono** is reserved for tabular metrics and methodology codes.

```yaml
typography:
  display-lg:
    fontFamily: "DM Sans"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 44px
    letterSpacing: -0.75px
  display-lg-mobile:
    fontFamily: "DM Sans"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "DM Sans"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.5px
  headline-md:
    fontFamily: "DM Sans"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.25px
  title-lg:
    fontFamily: "DM Sans"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "DM Sans"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  body-lg:
    fontFamily: "DM Sans"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "DM Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "DM Sans"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "DM Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  label-md:
    fontFamily: "DM Sans"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
  label-sm:
    fontFamily: "DM Sans"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.75px
  metric-lg:
    fontFamily: "DM Sans"
    fontSize: 26px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.25px
```

## Layout & Spacing

Desktop views use a **Fluid Grid** with asymmetric split-screen proportions (33% brand anchor panel, 67% centered workspace canvas) on authentication and onboarding flows, collapsing to a single vertical column on mobile (`< 1024px`). Spacing follows a strict 4px/8px base rhythm.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 40px
```

## Elevation & Depth

Hierarchy relies on **Ambient Shadows** and crisp tonal contrast. Floating cards (`surface-container-lowest`) sit on cool off-white backgrounds (`surface`) with a soft, wide-diffused slate shadow (`0 12px 36px -8px rgba(15, 23, 42, 0.08)`) and a hairline `1px` border (`outline-variant`). Primary CTA buttons carry a subtle tinted blue shadow (`0 6px 18px -4px rgba(29, 92, 229, 0.35)`).

## Shapes

Corners are refined and approachable: cards use generous `16px` (`lg`) rounding, while form inputs, icon badges, and primary buttons use `10px`–`12px` (`md`) rounding. Checkboxes use crisp `4px` (`sm`) corners.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 10px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Motion is crisp, purposeful, and understated. Interactive controls (buttons, inputs, links) respond within `150ms` using `ease-out` curves on `background-color`, `border-color`, `box-shadow`, and `transform`.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Language & Tone:** Spanish (Latin America / neutral enterprise Spanish). Analytical, confident, and transparent — never salesy or vague.
- **Capitalisation:** Sentence case for headlines and body copy (`Toma decisiones de software libre con confianza`), title case for primary auth titles (`Iniciar Sesión`), and uppercase tracking for compact metric labels (`FACTORES`, `SUBFACTORES`, `IA INTEGRADA`).
- **Action Labels:** Clear verb phrases (`Iniciar Sesión`, `Regístrate aquí`, `¿Olvidaste tu contraseña?`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html`: `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html`: `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Checkbox** → `@components/checkbox.html`: `checkbox-standard`, `checkbox-group`
- **Input Field** → `@components/input-field.html`: `input-field-text`, `input-field-icon`

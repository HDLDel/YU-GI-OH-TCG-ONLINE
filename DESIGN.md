# Duel Field Web — Design System

## Direction

The interface treats the duel field as a digital tabletop. The board owns the viewport, while the HUD and hand remain compact operational rails around it. The visual world is mineral navy, graphite metal, muted gold markings, cyan player state, and ruby opponent state.

## Materials and depth

- Use layered navy surfaces with a subtle radial light source rather than flat fills.
- The board uses a CSS perspective scene, a tilted surface, a recessed rim, a soft offset shadow, and inset borders.
- Zones are recessed slots with dashed inner boundaries; occupied cards use a warm card-back treatment.
- Keep borders restrained and let elevation come from blur, offset, and inset contrast.

## Typography

The interface uses a compact sans-serif UI voice. Condensed labels carry phases, zone names, and player roles; the readable sans carries actions and selection state. Labels are uppercase only for short operational metadata.

## Interaction language

- Cyan means local player focus, selection, and primary action.
- Ruby marks the opponent and opponent life points.
- Gold identifies table identity and field markings.
- Every zone is keyboard focusable and visibly highlights on focus and hover.
- The selected card remains visible in the bottom dock while the selected zone is outlined on the table.

## Responsive behavior

Desktop keeps the full tabletop as the dominant object. Narrow screens preserve the board's horizontal game geometry and compact the surrounding rails rather than making zones too small to read. Reduced motion removes board tilt transitions and card lifts.

## Implementation boundary

The first prototype is plain static HTML, CSS, and JavaScript in `web/`. It intentionally has no framework or backend dependency. Card scripts, expansions, and mappings remain outside the interface until the interaction model is approved.

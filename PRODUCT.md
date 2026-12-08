# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: plain static HTML, CSS, and JavaScript for the first duel-field prototype; desktop embedding will be decided later.

## Users

Players who want a visual Yu-Gi-Oh!-style duel table where cards can be placed and duel actions can be understood directly on the field.

## Product Purpose

Provide the first usable duel-field interface for a local YGO client: players see the board, zones, cards, phases, and life points in a clear, attractive scene.

## Positioning

The interface is a digital tabletop: it makes the physical placement and reading of a duel visible before a full rules engine or desktop wrapper is chosen.

## Operating Context

The field is used during a duel, with frequent selection of cards and zones, life-point changes, phase changes, and inspection of the opponent's and player's board state.

## Capabilities and Constraints

- The first build is a standalone web interface.
- It should resemble a Yu-Gi-Oh!-style duel field without copying proprietary game artwork.
- The board must feel dimensional, with a slightly tilted table, depth, shadows, and readable zones.
- Existing card scripts, expansions, and card-number/name mappings remain available for later integration.
- A desktop client wrapper is intentionally deferred.

## Evidence on Hand

- Card expansions and Lua scripts under `expansions/`.
- Card-number/name mapping under `data/mapping/`.
- Existing project documentation and data directories.
- No approved web visual system yet; the previous Qt interface was discarded.

## Product Principles

- The field is the primary object, not a surrounding dashboard.
- Duel state must be readable at a glance.
- Interactions should feel like placing and inspecting physical cards.
- Visual richness must not reduce zone clarity or action discoverability.

## Accessibility & Inclusion

Keyboard focus, visible focus states, sufficient contrast, reduced-motion support, and responsive behavior are required for the prototype.

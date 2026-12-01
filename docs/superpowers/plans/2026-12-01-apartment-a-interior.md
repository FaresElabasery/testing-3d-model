# Apartment A Interior Implementation Plan

> Execution: native, in this session (the user said "start").

**Goal:** Floor 1 → apartment A shows a furnished interactive 3D dollhouse view.
**Architecture:** A Blender script adds low-poly furniture to `Interior_F01_A` and exports a GLB; a small R3F viewer renders it in an overlay.
**Tech Stack:** Blender 5.3 `bpy`, Next 16, @react-three/fiber, drei.
**Spec:** `docs/superpowers/specs/2026-12-01-apartment-a-interior-design.md`

## Global Constraints
- Never save over `C:\Users\Fares\Downloads\SkyVista.blend`; save a copy (`copy=True`) to `tools/SkyVista-interior.blend`.
- No external models or new npm dependencies.
- Export excludes `F01-A | Apartment footprint`.

## Review Focus
- Furniture blocking a door or poking through a wall.
- Floors other than 1 offering the apartment.
- Esc inside the viewer returns to the floor panel, not straight to the tower.

### Task 1: Furniture and export
Files: create `tools/furnish_f01a.py` (idempotent; objects named `F01-A int | F | <item>`), output `public/models/apt-F01-A.glb` (recentred at origin, floor at y=0).
- [ ] Write and run the script; render a top view and check doors stay clear.

### Task 2: Viewer
Files: create `components/ApartmentViewer.tsx` (`{ onClose(): void }`); modify `components/TowerApp.tsx`, `app/globals.css`, `README.md`.
- [ ] Floor 1 panel gets a "شقة A" button that opens the viewer; Esc / back closes it.
- [ ] `npx tsc --noEmit`, `npm run build`, then check in the browser with no console errors.

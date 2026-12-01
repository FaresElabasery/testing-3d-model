// الأرقام دي جاية من موديل Blender (الوحدة = متر، الـ GLB بيحوّل Z-up إلى Y-up).
// tower-meta.json اتولّد من سكريبت التصدير: أول بلاطة 6.32، والمسافة بين الأدوار 3.25.
export const MODEL_URL = "/models/skyvista-tower.glb";
export const FLOORS = 40;
export const FLOOR_BASE = 6.32;
export const FLOOR_PITCH = 3.25;
export const TOWER_W = 24;
export const TOWER_D = 20;

export const floorName = (i: number) => `Floor_${String(i + 1).padStart(2, "0")}`;
export const floorY = (i: number) => FLOOR_BASE + i * FLOOR_PITCH + FLOOR_PITCH / 2;
export const floorLabel = (i: number) => i + 1; // index 0 = الدور 1

export const OVERVIEW = {
  position: [115, 80, 175] as [number, number, number],
  target: [0, 66, 0] as [number, number, number],
};

export const focusFor = (i: number) => {
  const y = floorY(i);
  return {
    position: [30, y + 9, 38] as [number, number, number],
    target: [0, y, 0] as [number, number, number],
  };
};

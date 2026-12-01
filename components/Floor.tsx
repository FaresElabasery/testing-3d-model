"use client";
import { useEffect, useMemo, useRef } from "react";
import { useFrame } from "@react-three/fiber";
import { Html } from "@react-three/drei";
import * as THREE from "three";
import { FLOOR_PITCH, TOWER_W, floorLabel, floorY } from "@/lib/tower";

type Props = {
  index: number;
  node: THREE.Object3D; // Floor_XX من ملف الـ GLB
  hovered: boolean;
  selected: number | null;
  onHover: (i: number | null) => void;
  onSelect: (i: number) => void;
};

const GOLD = new THREE.Color("#ffc86b");

type Mat = THREE.MeshStandardMaterial & { __e?: THREE.Color; __ei?: number };

export default function Floor({ index, node, hovered, selected, onHover, onSelect }: Props) {
  // الخامات في الـ GLB مشتركة بين كل الأدوار، فبنعمل نسخة لكل دور عشان نلوّن دور واحد بس
  const mats = useMemo(() => {
    const list: Mat[] = [];
    node.traverse((o) => {
      const m = o as THREE.Mesh;
      if (!m.isMesh) return;
      const clone = (x: THREE.Material) => {
        const c = x.clone() as Mat;
        c.__e = c.emissive.clone();
        c.__ei = c.emissiveIntensity;
        list.push(c);
        return c;
      };
      m.material = Array.isArray(m.material) ? m.material.map(clone) : clone(m.material);
    });
    return list;
  }, [node]);

  const h = useRef(0); // درجة الـ highlight من 0 إلى 1
  const d = useRef(1); // الشفافية (1 = ظاهر، أقل = مبهت)
  const isSelected = selected === index;
  const dimmed = selected !== null && !isSelected;

  useEffect(() => {
    document.body.style.cursor = "";
  }, [selected]);

  useFrame((_, dt) => {
    const k = 1 - Math.pow(0.0005, dt);
    h.current += (((hovered || isSelected) ? 1 : 0) - h.current) * k;
    d.current += ((dimmed ? 0.07 : 1) - d.current) * k;
    const fading = d.current < 0.995;
    for (const m of mats) {
      m.emissive.copy(m.__e!).lerp(GOLD, h.current * 0.55);
      m.emissiveIntensity = (m.__ei ?? 0) + h.current * 0.45;
      m.transparent = fading;
      m.depthWrite = !fading;
      m.opacity = d.current;
    }
  });

  return (
    <group>
      <primitive
        object={node}
        onPointerOver={(e: any) => {
          if (selected !== null) return;
          e.stopPropagation();
          onHover(index);
          document.body.style.cursor = "pointer";
        }}
        onPointerOut={() => {
          onHover(null);
          document.body.style.cursor = "";
        }}
        onClick={(e: any) => {
          if (selected !== null) return;
          e.stopPropagation();
          onSelect(index);
        }}
      />
      {hovered && selected === null && (
        <Html position={[TOWER_W / 2 + 4, floorY(index), 0]} style={{ pointerEvents: "none" }}>
          <div className="tip">الدور {floorLabel(index)}</div>
        </Html>
      )}
    </group>
  );
}

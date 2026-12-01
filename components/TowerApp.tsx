"use client";
import { useEffect, useState } from "react";
import Scene from "./Scene";
import ApartmentViewer from "./ApartmentViewer";
import { FLOORS, floorLabel } from "@/lib/tower";

export default function TowerApp() {
  const [hovered, setHovered] = useState<number | null>(null);
  const [selected, setSelected] = useState<number | null>(null);

  const [aptOpen, setAptOpen] = useState(false);

  // Esc بيرجع خطوة واحدة: من الشقة للدور، ومن الدور للعمارة
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      if (aptOpen) setAptOpen(false);
      else setSelected(null);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [aptOpen]);

  return (
    <main className="stage">
      <Scene hovered={hovered} selected={selected} setHovered={setHovered} setSelected={setSelected} />

      <header className="hud title">
        <h1>SkyVista</h1>
        <p>{selected === null ? "حرّك الماوس على العمارة واختار دور" : `الدور ${floorLabel(selected)}`}</p>
      </header>

      {/* شريط الأدوار الجانبي: بيتزامن مع الـ hover وبديل للموبايل */}
      {selected === null && (
        <nav className="hud rail" aria-label="الأدوار">
          {Array.from({ length: FLOORS }, (_, k) => FLOORS - 1 - k).map((i) => (
            <button
              key={i}
              className={hovered === i ? "on" : ""}
              onMouseEnter={() => setHovered(i)}
              onMouseLeave={() => setHovered(null)}
              onClick={() => setSelected(i)}
              aria-label={`الدور ${floorLabel(i)}`}
            />
          ))}
        </nav>
      )}

      {selected !== null && (
        <aside className="hud panel">
          <h2>الدور {floorLabel(selected)}</h2>
          {selected === 0 ? (
            <>
              <p>شقة A جاهزة بالإنتيريور. باقي الشقق والـ 360 جايين بعدين.</p>
              <button className="primary" onClick={() => setAptOpen(true)}>شوف شقة A من جوه</button>
            </>
          ) : (
            <p>الإنتيريور متاح حالياً في الدور 1 بس (شقة A).</p>
          )}
          <button onClick={() => setSelected(null)}>← رجوع للعمارة (Esc)</button>
        </aside>
      )}

      {aptOpen && <ApartmentViewer onClose={() => setAptOpen(false)} />}
    </main>
  );
}

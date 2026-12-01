"use client";
import { Suspense, useEffect } from "react";
import { Canvas } from "@react-three/fiber";
import { Bounds, Environment, Lightformer, OrbitControls, useGLTF, useProgress } from "@react-three/drei";
import * as THREE from "three";

const URL = "/models/apt-F01-A.glb";

function Apartment() {
  const { scene } = useGLTF(URL);
  useEffect(() => {
    scene.traverse((o) => {
      if ((o as THREE.Mesh).isMesh) o.castShadow = o.receiveShadow = true;
    });
  }, [scene]);
  return <primitive object={scene} />;
}

// خارج الـ Canvas: <Html> كـ fallback بيرمي خطأ unmount مع React 19
function Loading() {
  const active = useProgress((s) => s.active);
  return active ? <div className="loading">بنحمّل الشقة…</div> : null;
}

export default function ApartmentViewer({ onClose }: { onClose: () => void }) {
  return (
    <div className="apt" role="dialog" aria-modal="true" aria-label="شقة A">
      <Canvas shadows camera={{ position: [-3, 16, 9], fov: 35, near: 0.1, far: 200 }} dpr={[1, 2]}>
        <color attach="background" args={["#0b1020"]} />
        <hemisphereLight args={["#fff4e0", "#2a2f45", 0.7]} />
        <directionalLight
          castShadow
          position={[-6, 12, 7]}
          intensity={1.8}
          color="#ffe2b8"
          shadow-mapSize={[2048, 2048]}
          shadow-camera-left={-8}
          shadow-camera-right={8}
          shadow-camera-top={8}
          shadow-camera-bottom={-8}
          shadow-bias={-0.0004}
          shadow-normalBias={0.02}
        />
        <Suspense fallback={null}>
          <Bounds fit clip observe margin={1.3}>
            <Apartment />
          </Bounds>
          <Environment resolution={128}>
            <Lightformer form="rect" intensity={1.2} color="#ffffff" position={[0, 8, 0]} rotation-x={Math.PI / 2} scale={[14, 14, 1]} />
            <Lightformer form="rect" intensity={0.8} color="#ffcf8a" position={[0, 3, 10]} scale={[14, 5, 1]} />
          </Environment>
        </Suspense>
        <OrbitControls makeDefault enablePan={false} minDistance={5} maxDistance={40} maxPolarAngle={Math.PI / 2.4} />
      </Canvas>
      <Loading />

      <header className="hud title">
        <h1>شقة A</h1>
        <p>الدور 1 — اسحب للّف، وقرّب بالعجلة</p>
      </header>
      <button className="hud back" onClick={onClose} autoFocus>← رجوع للدور (Esc)</button>
    </div>
  );
}

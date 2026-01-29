"use client";
import { useCallback, useEffect, useState } from "react";

const STORAGE_KEY = "colorblindMode";

export function useColorblindMode() {
  const [isColorblind, setIsColorblind] = useState<boolean>(() => {
    try {
      if (typeof window === "undefined") return false;
      return localStorage.getItem(STORAGE_KEY) === "true";
    } catch {
      return false;
    }
  });

  useEffect(() => {
    try {
      if (isColorblind) {
        document.documentElement.classList.add("daltonic");
      } else {
        document.documentElement.classList.remove("daltonic");
      }
      localStorage.setItem(STORAGE_KEY, String(isColorblind));
    } catch (e) {
      // ignore (SSR or sandboxed)
    }
  }, [isColorblind]);

  useEffect(() => {
    const onStorage = (e: StorageEvent) => {
      if (e.key === STORAGE_KEY) {
        setIsColorblind(e.newValue === "true");
      }
    };
    if (typeof window !== "undefined") {
      window.addEventListener("storage", onStorage);
      return () => window.removeEventListener("storage", onStorage);
    }
  }, []);

  const toggle = useCallback(() => setIsColorblind((v) => !v), []);

  return { isColorblind, toggle } as const;
}

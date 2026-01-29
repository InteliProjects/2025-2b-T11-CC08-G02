"use client";

import { useEffect } from 'react';
import { usePathname, useRouter } from 'next/navigation';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { ROUTES } from '@/constants';
import { isAuthenticated } from '@/utils';

export function AppLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();

  const isAuthRoute = pathname === ROUTES.LOGIN || pathname === ROUTES.REGISTER;

  useEffect(() => {
    if (!pathname) return;
    if (isAuthRoute) {
      if (isAuthenticated()) {
        router.replace(ROUTES.ACTIVITIES);
      }
      return;
    }
    if (!isAuthenticated()) {
      router.replace(ROUTES.LOGIN);
    }
  }, [pathname, isAuthRoute, router]);

  if (isAuthRoute) {
    return (
      <main className="min-h-screen bg-gray-50">
        {children}
      </main>
    );
  }

  return (
    <div className="flex h-screen flex-col">
      <Header />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar />
        <main className="flex-1 overflow-y-auto bg-gray-50">
          {children}
        </main>
      </div>
    </div>
  );
}

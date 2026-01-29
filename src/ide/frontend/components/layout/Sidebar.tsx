'use client';

import { useState } from 'react';
import Link from 'next/link';
import { cn } from '@/lib/utils';
import { ROUTES } from '@/constants';
import { usePathname } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { LayoutDashboard, Users, Target, Menu, X, MessageSquare } from 'lucide-react';

const menuItems = [
  { label: 'Dashboard', href: ROUTES.HOME, icon: LayoutDashboard },
  { label: 'Pacientes', href: ROUTES.PATIENTS, icon: Users },
  { label: 'Atividades', href: ROUTES.ACTIVITIES, icon: Target },
  { label: 'Assistente IA', href: '/activities/chat', icon: MessageSquare }
];

export function Sidebar() {
  const pathname = usePathname();
  const [isCollapsed, setIsCollapsed] = useState(false);

  if (isCollapsed) {
    return (
      <aside className="border-r border-gray-200 bg-white">
        <div className="flex h-full flex-col items-center p-2">
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setIsCollapsed(false)}
            className="h-10 w-10"
          >
            <Menu className="h-5 w-5" />
          </Button>
        </div>
      </aside>
    );
  }

  return (
    <aside className="w-64 border-r border-gray-200 bg-white transition-all">
      <div className="flex h-full flex-col">
        <div className="flex items-center justify-between p-4">
          <span className="text-sm font-semibold text-gray-900">Menu</span>
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setIsCollapsed(true)}
            className="h-8 w-8"
          >
            <X className="h-4 w-4" />
          </Button>
        </div>
        <nav className="flex-1 px-4 pb-4">
          <ul className="space-y-1">
            {menuItems.map((item) => {
              const isActive = pathname === item.href;
              const Icon = item.icon;
              return (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    className={cn(
                      'flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors',
                      isActive
                        ? 'bg-gray-100 text-gray-900'
                        : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                    )}
                  >
                    <Icon className="h-5 w-5" />
                    <span>{item.label}</span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </nav>
      </div>
    </aside>
  );
}
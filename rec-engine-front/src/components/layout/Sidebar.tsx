// src/components/layout/Sidebar.tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { FC } from "react";

interface SidebarProps {
  className?: string;
}

const navItems = [
  { label: "Dashboard", href: "/" },
  { label: "Créer une vidéo", href: "/create-video" },
  { label: "Mes projets", href: "/projects" },
  { label: "Paramètres", href: "/settings" },
];

const Sidebar: FC<SidebarProps> = ({ className = "" }) => {
  const pathname = usePathname();

  return (
    <aside className={`${className} bg-gray-50 border-r border-gray-200 p-4 flex flex-col`}>
      <div className="mb-8">
        <h1 className="text-2xl font-semibold">REC.AI</h1>
      </div>

      <nav className="flex-1">
        <ul className="space-y-2">
          {navItems.map((item) => {
            const isActive = pathname === item.href;
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className={`block px-3 py-2 rounded-md text-base font-medium hover:bg-gray-100 ${
                    isActive ? "bg-gray-200 font-semibold" : "text-gray-700"
                  }`}
                >
                  {item.label}
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>

      <div className="mt-auto pt-4 border-t border-gray-200">
        <Link
          href="/logout"
          className="block px-3 py-2 rounded-md text-base font-medium text-red-600 hover:bg-red-50"
        >
          Déconnexion
        </Link>
      </div>
    </aside>
  );
};

export default Sidebar;

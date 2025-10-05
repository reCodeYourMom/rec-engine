// src/app/layout.tsx
"use client";

import { ReactNode } from "react";
import { usePathname } from "next/navigation";
import Sidebar from "../components/layout/Sidebar";

interface RootLayoutProps {
  children: ReactNode;
}

export default function RootLayout({ children }: RootLayoutProps) {
  const pathname = usePathname();
  const hideSidebar = pathname.startsWith("/create-video");

  return (
    <html lang="fr">
      <body className="flex h-screen overflow-hidden bg-white">
        {/* Sidebar uniquement si on n’est pas sur /create-video */}
        {!hideSidebar && <Sidebar className="w-[180px] md:w-[264px]" />}

        <main className="flex-1 overflow-auto">
          {children}
        </main>
      </body>
    </html>
  );
}

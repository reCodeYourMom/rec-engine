// src/components/ui/Container.tsx
import React, { FC, ReactNode } from "react";

interface ContainerProps {
  /** Contenu à afficher dans le container */
  children: ReactNode;
  /** Classes supplémentaires pour l’encapsulant */
  className?: string;
}

const Container: FC<ContainerProps> = ({ children, className = "" }) => {
  const classes = [
    "max-w-screen-xl mx-auto px-4 sm:px-6 lg:px-8",
    className,
  ]
    .filter(Boolean)
    .join(" ");

  return <div className={classes}>{children}</div>;
};

export default Container;

// src/components/ui/Card.tsx
import React, { FC, ReactNode } from "react";

interface CardProps {
  /** Contenu du Card */
  children: ReactNode;
  /** Classe additionnelle pour le container */
  className?: string;
  /** Shadow intensity: "sm" | "md" | "lg" */
  shadow?: "sm" | "md" | "lg";
  /** Padding interne */
  padding?: "sm" | "md" | "lg";
}

const Card: FC<CardProps> = ({
  children,
  className = "",
  shadow = "md",
  padding = "md",
}) => {
  // Shadow styles
  const shadowMap: Record<string, string> = {
    sm: "shadow-sm",
    md: "shadow-md",
    lg: "shadow-lg",
  };
  const shadowClass = shadowMap[shadow] || shadowMap.md;

  // Padding styles
  const paddingMap: Record<string, string> = {
    sm: "p-4",
    md: "p-6",
    lg: "p-8",
  };
  const paddingClass = paddingMap[padding] || paddingMap.md;

  const classes = ["bg-white rounded-lg border border-gray-200", shadowClass, paddingClass, className]
    .filter(Boolean)
    .join(" ");

  return <div className={classes}>{children}</div>;
};

export default Card;

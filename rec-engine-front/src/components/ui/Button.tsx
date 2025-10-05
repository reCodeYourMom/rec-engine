// src/components/ui/Button.tsx
import React, { ButtonHTMLAttributes, FC } from "react";

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  /** Variant of the button: primary (filled) or secondary (outlined) */
  variant?: "primary" | "secondary";
  /** Size of the button */
  size?: "sm" | "md" | "lg";
  /** Full width button */
  fullWidth?: boolean;
}

const Button: FC<ButtonProps> = ({
  children,
  variant = "primary",
  size = "md",
  fullWidth = false,
  disabled = false,
  className = "",
  ...props
}) => {
  // Base styles
  const baseStyles =
    "inline-flex items-center justify-center font-medium rounded-lg transition focus:outline-none focus:ring-2 focus:ring-offset-2";

  // Variant styles
  const variantStyles =
    variant === "primary"
      ? "bg-blue-600 text-white hover:bg-blue-700 focus:ring-blue-500 disabled:bg-blue-300 disabled:cursor-not-allowed"
      : "border border-blue-600 text-blue-600 hover:bg-blue-50 focus:ring-blue-500 disabled:border-blue-300 disabled:text-blue-300 disabled:cursor-not-allowed";

  // Size styles
  const sizeStylesMap: Record<string, string> = {
    sm: "px-3 py-1.5 text-sm",
    md: "px-4 py-2 text-base",
    lg: "px-5 py-3 text-lg",
  };
  const sizeStyles = sizeStylesMap[size] || sizeStylesMap.md;

  // Full width
  const widthStyles = fullWidth ? "w-full" : "w-auto";

  const classes = [baseStyles, variantStyles, sizeStyles, widthStyles, className]
    .filter(Boolean)
    .join(" ");

  return (
    <button className={classes} disabled={disabled} {...props}>
      {children}
    </button>
  );
};

export default Button;

// src/components/ui/Input.tsx
import React, { FC, InputHTMLAttributes, TextareaHTMLAttributes } from "react";

interface BaseInputProps {
  /** Label for the input or textarea */
  label?: string;
  /** Error message shown below the field */
  error?: string;
  /** Full width field */
  fullWidth?: boolean;
  /** Custom container classes */
  className?: string;
}

type InputProps = BaseInputProps & (
  | (InputHTMLAttributes<HTMLInputElement> & { multiline?: false })
  | (TextareaHTMLAttributes<HTMLTextAreaElement> & { multiline: true })
);

const Input: FC<InputProps> = ({
  label,
  error,
  fullWidth = true,
  className = "",
  multiline,
  ...props
}) => {
  const containerClass = [fullWidth ? "w-full" : "w-auto", className]
    .filter(Boolean)
    .join(" ");

  const baseClass =
    "block border rounded-md px-4 py-2 focus:outline-none focus:ring-2 focus:ring-primary transition";

  const borderColor = error ? "border-error" : "border-gray-300";
  const textColor = error ? "text-error" : "text-text-primary";

  return (
    <div className={containerClass}>
      {label && (
        <label className="block mb-1 text-sm font-medium text-text-primary">
          {label}
        </label>
      )}

      {multiline ? (
        <textarea
          className={`${baseClass} ${borderColor} ${textColor} resize-y min-h-[80px]`}
          {...(props as TextareaHTMLAttributes<HTMLTextAreaElement>)}
        />
      ) : (
        <input
          className={`${baseClass} ${borderColor} ${textColor}`}
          {...(props as InputHTMLAttributes<HTMLInputElement>)}
        />
      )}

      {error && (
        <p className="mt-1 text-sm text-error" role="alert">
          {error}
        </p>
      )}
    </div>
  );
};

export default Input;

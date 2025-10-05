/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/**/*.{js,jsx,ts,tsx,html}',
    "./src/app/**/*.{js,ts,jsx,tsx}",
    "./src/components/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        primary: '#3B82F6',       // Boutons, actions principales
        secondary: '#64748B',     // Actions secondaires
        accent: '#10B981',        // Validation, succès
        error: '#EF4444',         // États d’erreur
        background: '#FFFFFF',    // Couleur de fond principale
        'text-primary': '#111827',// Texte standard
        'text-muted': '#6B7280',  // Légendes, placeholder
      },
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui'],
      },
      borderRadius: {
        'standard': '1rem',       // Rounded-2xl (16px)
      },
      spacing: {
        '4': '1rem',              // Padding/gap standard (16px)
      },
    },
  },
  plugins: [],
};

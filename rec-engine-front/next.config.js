/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,

  // Active l’App Router (par défaut en Next.js 15, mais explicite si besoin)
  experimental: {
    appDir: true,
  },

  // Configuration du serveur pour accepter jusqu’à 30 Mo de payload
  server: {
    bodySizeLimit: '30mb',
  },

  // Supprimez swcMinify : Turbopack gère déjà la minification en dev et prod
  // Pas de section serverActions ou experimental.serverActions ici
};

module.exports = nextConfig;

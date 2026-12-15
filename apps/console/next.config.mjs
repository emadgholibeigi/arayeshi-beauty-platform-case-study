/** @type {import('next').NextConfig} */
const nextConfig = {
  poweredByHeader: false,
  reactStrictMode: true,
  output: "standalone",
  transpilePackages: ["@arayeshi/design-tokens"],
};

export default nextConfig;

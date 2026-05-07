import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// config define la integracion de Vite con React.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
  },
});

import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./styles.css";

// rootElement es el nodo HTML donde se monta React.
const rootElement = document.getElementById("root");

if (!rootElement) {
  throw new Error("No se encontro el contenedor root.");
}

// root controla el ciclo de vida de la aplicacion React.
const root = ReactDOM.createRoot(rootElement);

root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);

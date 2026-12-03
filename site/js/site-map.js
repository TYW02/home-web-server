// js/site-map.js
// Central registry of all folders and pages on your Raspberry Pi server.

const SITE_MAP = [
  {
    folder: "ROOT // /",
    folderDesc: "Core system entry points and node overview.",
    pages: [
      {
        name: "Command Node (Home)",
        path: "index.html",
        tag: "CORE",
        desc: "Main Tactical HUD landing page and interactive AI terminal."
      },
      {
        name: "System Directory",
        path: "directory.html",
        tag: "INDEX",
        desc: "Visual map of all hosted folders, pages, and technical notes."
      }
    ]
  },
  {
    folder: "NOTES // /notes/",
    folderDesc: "Technical study logs, AI architectures, and hardware setups.",
    pages: [
      {
        name: "AI & Neural Architectures",
        path: "notes/ai-systems.html",
        tag: "ML / AI",
        desc: "Notes on model evaluation, tensor operations, and local inference."
      },
      {
        name: "Raspberry Pi Server Setup",
        path: "notes/raspberry-pi.html",
        tag: "INFRA",
        desc: "ARM HTTP hosting, network configuration, and systemd services."
      }
    ]
  },
  {
    folder: "LABS // /projects/",
    folderDesc: "Self-hosted utilities and experimental sandboxes.",
    pages: [
      {
        name: "Geass Telemetry Sandbox",
        path: "projects/telemetry.html",
        tag: "EXP",
        desc: "Visual HUD components and SVG reticle experiments."
      }
    ]
  }
];
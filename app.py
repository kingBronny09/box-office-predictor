<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🎬 BOXOFFICEIQ</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {
      --bg-dark: #090612;
      --card-bg: rgba(14, 11, 24, 0.85);
      --border-glass: rgba(255, 255, 255, 0.2);
      --green: #10B981;
      --red: #EF4444;
      --text-main: #FFFFFF;
      --text-muted: rgba(255, 255, 255, 0.68);
    }

    * {
      box-sizing: border-box;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }

    body {
      margin: 0;
      min-height: 100vh;
      background-color: var(--bg-dark);
      background-image:
        radial-gradient(circle at 10% 90%, rgba(16, 185, 129, 0.45), transparent 45%),
        radial-gradient(circle at 90% 10%, rgba(168, 85, 247, 0.45), transparent 45%);
      background-attachment: fixed;
      color: var(--text-main);
      padding: 24px 16px 64px;
    }

    .top-left-brand {
      position: fixed;
      top: 18px;
      left: 24px;
      z-index: 9999;
      font-size: 1.25rem;
      font-weight: 900;
      letter-spacing: 0.1em;
      color: #FFFFFF;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);
      user-select: none;
    }

    .container {
      max-width: 740px;
      margin: 36px auto 0;
    }

    .tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.15);
      margin-bottom: 22px;
    }

    .tab-btn {
      background: transparent;
      border: none;
      border-bottom: 3px solid transparent;
      color: rgba(255, 255, 255, 0.65);
      font-size: 0.9rem;
      font-weight: 700;
      padding: 10px 14px;
      cursor: pointer;
      transition: color 0.2s, border-color 0.2s;
    }

    .tab-btn:hover {
      color: #FFFFFF;
    }

    .tab-btn.active {
      color: #FFFFFF;
      border-bottom: 3px solid #FFFFFF;
    }

    .tab-panel {
      display: none;
    }

    .tab-panel.active {
      display: block;
    }

    .card {
      background: var(--card-bg);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid var(--border-glass);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 24px;
    }

    .spacer-96 {
      height: 72px;
    }

    h2 {
      margin: 0;
      font-size: 1.45rem;
      font-weight: 800;
    }

    h3 {
      margin: 0 0 6px;
      font-size: 1.2rem;
      font-weight: 800;
    }

    .home-title {
      text-align: center;
      font-weight: 900;
      letter-spacing: 0.08em;
    }

    hr {
      border: none;
      border-top: 1px solid rgba(255, 255, 255, 0.15);
      margin: 16px 0;
    }

    p, li {
      line-height: 1.6;
      font-size: 0.98rem;
    }

    .caption {
      color: var(--text-muted);
      font-size: 0.86rem;
      margin-top: 6px;
    }

    .form-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      margin-bottom: 16px;
    }

    .form-row label {
      font-weight: 700;
      flex: 1.3;
    }

    .form-control {
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
    }

    input[type="number"] {
      width: 100%;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.22);
      border-radius: 8px;
      color: #FFFFFF;
      padding: 10px 12px;
      font-size: 1rem;
      font-weight: 600;
    }

    input[type="range"] {
      width: 100%;
      accent-color: #FFFFFF;
      cursor: pointer;
    }

    .slider-val {
      font-weight: 800;
      font-size: 0.95rem;
      margin-bottom: 4px;
      color: #FFFFFF;
    }

    .btn-white {
      width: 100%;
      background: #FFFFFF;
      color: #090612;
      font-weight: 800;
      letter-spacing: 0.08em;
      border: none;
      border-radius: 10px;
      padding: 12px 18px;
      font-size: 1.05rem;
      cursor: pointer;
      margin-top: 8px;
      transition: opacity 0.2s;
    }

    .btn-white:hover {
      opacity: 0.9;
    }

    .result-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin: 12px

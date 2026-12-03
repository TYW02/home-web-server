// js/terminal.js
// Modular command-line interface for Knightmare-OS pages.

class HudTerminal {
  constructor({ outputId, formId, inputId, prompt = 'ZERO@PI:~$', commands = {} }) {
    this.outputEl = document.getElementById(outputId);
    this.formEl = document.getElementById(formId);
    this.inputEl = document.getElementById(inputId);
    this.prompt = prompt;
    this.commands = commands;

    if (this.outputEl && this.formEl && this.inputEl) {
      this.init();
    }
  }

  init() {
    this.formEl.addEventListener('submit', (e) => {
      e.preventDefault();
      this.execute(this.inputEl.value);
      this.inputEl.value = '';
    });
  }

  appendLog(text, type = 'sys') {
    const div = document.createElement('div');
    div.className = `log-line ${type}`;
    div.textContent = text;
    this.outputEl.appendChild(div);
    this.outputEl.scrollTop = this.outputEl.scrollHeight;
  }

  execute(rawCmd) {
    const clean = rawCmd.trim().toLowerCase();
    if (!clean) return;

    this.appendLog(`${this.prompt} ${rawCmd}`, 'cmd');

    if (clean === 'clear') {
      this.outputEl.innerHTML = '';
      return;
    }

    const handler = this.commands[clean];
    if (typeof handler === 'function') {
      handler(this);
    } else if (typeof handler === 'string') {
      this.appendLog(handler, clean === 'geass' ? 'alert' : 'sys');
    } else {
      this.appendLog(`Unknown directive '${clean}'. Type 'help' for valid commands.`, 'alert');
    }
  }

  runQuick(cmdName) {
    this.execute(cmdName);
    this.inputEl.focus();
  }
}
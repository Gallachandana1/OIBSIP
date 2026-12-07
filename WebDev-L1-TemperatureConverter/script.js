/**
 * ThermoConvert Pro — JavaScript Engine
 * Track: Web Development & Designing | Level 1 Task 3
 * Author: Galla Chandana (OIBSIP)
 */

document.addEventListener('DOMContentLoaded', () => {
  // DOM Elements
  const tempInput = document.getElementById('tempInput');
  const clearInputBtn = document.getElementById('clearInputBtn');
  const validationMsg = document.getElementById('validationMsg');
  const convertBtn = document.getElementById('convertBtn');
  const resetBtn = document.getElementById('resetBtn');
  const absoluteZeroAlert = document.getElementById('absoluteZeroAlert');
  const alertDetail = document.getElementById('alertDetail');

  // Result displays
  const valCelsius = document.getElementById('valCelsius');
  const valFahrenheit = document.getElementById('valFahrenheit');
  const valKelvin = document.getElementById('valKelvin');
  const valRankine = document.getElementById('valRankine');

  const cardCelsius = document.getElementById('cardCelsius');
  const cardFahrenheit = document.getElementById('cardFahrenheit');
  const cardKelvin = document.getElementById('cardKelvin');
  const cardRankine = document.getElementById('cardRankine');

  const formulaText = document.getElementById('formulaText');
  const historyList = document.getElementById('historyList');
  const clearHistoryBtn = document.getElementById('clearHistoryBtn');
  const presetButtons = document.querySelectorAll('.preset-btn');
  const unitRadios = document.querySelectorAll('input[name="unitScale"]');

  // History buffer
  let history = [];

  // Helper: Get currently selected unit
  function getSelectedUnit() {
    const checked = document.querySelector('input[name="unitScale"]:checked');
    return checked ? checked.value : 'C';
  }

  // Validate input value
  function validateInput(raw) {
    const trimmed = raw.trim();
    if (trimmed === '') {
      return { isValid: false, error: 'Please enter a temperature value.' };
    }
    // Reject non-numeric input (allow optional leading sign and decimal point)
    if (!/^-?\d*(\.\d+)?$/.test(trimmed) || trimmed === '-' || trimmed === '.') {
      return { isValid: false, error: 'Invalid input. Please enter a valid number (e.g., 25, -10.5).' };
    }
    const val = parseFloat(trimmed);
    if (isNaN(val)) {
      return { isValid: false, error: 'Input is not a recognized numeric value.' };
    }
    return { isValid: true, val: val };
  }

  // Check for absolute zero physical violations
  function checkAbsoluteZero(val, unit) {
    if (unit === 'C' && val < -273.15) {
      return { isViolated: true, threshold: '−273.15°C' };
    }
    if (unit === 'F' && val < -459.67) {
      return { isViolated: true, threshold: '−459.67°F' };
    }
    if (unit === 'K' && val < 0) {
      return { isViolated: true, threshold: '0 Kelvin' };
    }
    return { isViolated: false };
  }

  // Perform thermodynamic conversions
  function convert(val, unit) {
    let c, f, k, r;
    let formulaDesc = '';

    if (unit === 'C') {
      c = val;
      f = (val * 9 / 5) + 32;
      k = val + 273.15;
      r = (val + 273.15) * 9 / 5;
      formulaDesc = `Base unit: ${val}°C → °F = (${val} × 9/5) + 32 | K = ${val} + 273.15 | °R = (${val} + 273.15) × 9/5`;
    } else if (unit === 'F') {
      c = (val - 32) * 5 / 9;
      f = val;
      k = (val - 32) * 5 / 9 + 273.15;
      r = val + 459.67;
      formulaDesc = `Base unit: ${val}°F → °C = (${val} - 32) × 5/9 | K = (${val} - 32) × 5/9 + 273.15 | °R = ${val} + 459.67`;
    } else if (unit === 'K') {
      c = val - 273.15;
      f = (val - 273.15) * 9 / 5 + 32;
      k = val;
      r = val * 9 / 5;
      formulaDesc = `Base unit: ${val} K → °C = ${val} - 273.15 | °F = (${val} - 273.15) × 9/5 + 32 | °R = ${val} × 9/5`;
    }

    return { c, f, k, r, formulaDesc };
  }

  // Format floating values cleanly
  function formatNum(num) {
    return Number(num.toFixed(2)).toLocaleString();
  }

  // Update UI with calculated results
  function updateUI() {
    const raw = tempInput.value;
    const validation = validateInput(raw);

    if (!validation.isValid) {
      tempInput.classList.add('invalid');
      validationMsg.textContent = validation.error;
      resetResults();
      return;
    }

    tempInput.classList.remove('invalid');
    validationMsg.textContent = '';

    const unit = getSelectedUnit();
    const val = validation.val;

    // Check physical boundary
    const absCheck = checkAbsoluteZero(val, unit);
    if (absCheck.isViolated) {
      absoluteZeroAlert.style.display = 'flex';
      alertDetail.textContent = `Warning: ${val}°${unit} is below Absolute Zero (${absCheck.threshold}). In classical thermodynamics, negative absolute temperatures are physically impossible. Calculations are displayed mathematically.`;
    } else {
      absoluteZeroAlert.style.display = 'none';
    }

    // Convert
    const results = convert(val, unit);

    valCelsius.textContent = `${formatNum(results.c)} °C`;
    valFahrenheit.textContent = `${formatNum(results.f)} °F`;
    valKelvin.textContent = `${formatNum(results.k)} K`;
    valRankine.textContent = `${formatNum(results.r)} °R`;

    formulaText.textContent = results.formulaDesc;

    // Highlight source card
    highlightSourceCard(unit);

    // Append to history
    addToHistory(val, unit, results);
  }

  function highlightSourceCard(unit) {
    [cardCelsius, cardFahrenheit, cardKelvin, cardRankine].forEach(c => c.classList.remove('active-source'));
    if (unit === 'C') cardCelsius.classList.add('active-source');
    if (unit === 'F') cardFahrenheit.classList.add('active-source');
    if (unit === 'K') cardKelvin.classList.add('active-source');
  }

  function resetResults() {
    valCelsius.textContent = '--';
    valFahrenheit.textContent = '--';
    valKelvin.textContent = '--';
    valRankine.textContent = '--';
    formulaText.textContent = 'Select a temperature and click Convert to inspect the exact derivation.';
    absoluteZeroAlert.style.display = 'none';
    [cardCelsius, cardFahrenheit, cardKelvin, cardRankine].forEach(c => c.classList.remove('active-source'));
  }

  function addToHistory(inputVal, unit, res) {
    const timestamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    const record = {
      text: `${inputVal}°${unit} ➔ ${formatNum(res.c)}°C | ${formatNum(res.f)}°F | ${formatNum(res.k)}K`,
      time: timestamp
    };

    history.unshift(record);
    if (history.length > 5) history.pop();

    renderHistory();
  }

  function renderHistory() {
    if (history.length === 0) {
      historyList.innerHTML = '<li class="history-empty">No calculations yet. Enter a value above.</li>';
      return;
    }

    historyList.innerHTML = history.map(item => `
      <li class="history-item">
        <span>${item.text}</span>
        <span style="color: var(--text-dim); font-size: 0.75rem;">${item.time}</span>
      </li>
    `).join('');
  }

  // Event Listeners
  convertBtn.addEventListener('click', updateUI);

  // Live convert on Enter key
  tempInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      updateUI();
    }
  });

  // Clear input
  clearInputBtn.addEventListener('click', () => {
    tempInput.value = '';
    tempInput.focus();
    tempInput.classList.remove('invalid');
    validationMsg.textContent = '';
    resetResults();
  });

  // Radio button changes auto-convert if value exists
  unitRadios.forEach(radio => {
    radio.addEventListener('change', () => {
      if (tempInput.value.trim() !== '') {
        updateUI();
      }
    });
  });

  // Presets
  presetButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.getAttribute('data-val');
      const unit = btn.getAttribute('data-unit');

      tempInput.value = val;
      const targetRadio = document.querySelector(`input[name="unitScale"][value="${unit}"]`);
      if (targetRadio) targetRadio.checked = true;

      updateUI();
    });
  });

  // Reset button
  resetBtn.addEventListener('click', () => {
    tempInput.value = '';
    tempInput.classList.remove('invalid');
    validationMsg.textContent = '';
    document.querySelector('input[name="unitScale"][value="C"]').checked = true;
    resetResults();
  });

  // Clear history
  clearHistoryBtn.addEventListener('click', () => {
    history = [];
    renderHistory();
  });

  // Initial trigger with sample 25°C room temp
  tempInput.value = '25';
  updateUI();
});


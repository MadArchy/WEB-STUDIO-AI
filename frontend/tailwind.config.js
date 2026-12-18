/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        display: ['"Inter Tight"', 'Inter', 'system-ui', 'sans-serif'],
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      colors: {
        studio: {
          bg: '#05060A',
          surface: '#0B0F1A',
          panel: '#101626',
          cyan: '#22D3EE',
          sky: '#38BDF8',
          emerald: '#10B981',
        },
      },
    },
  },
  plugins: [],
};

import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  fullyParallel: true,
  retries: process.env.CI ? 1 : 0, // shared CI runners are slower; a retried pass is reported as "flaky", never hidden
  reporter: [['list']],
  use: { baseURL: 'http://localhost:4322/catalan-basic/' },
  webServer: { command: 'npm run build && npx astro preview --port 4322', url: 'http://localhost:4322/catalan-basic/', reuseExistingServer: false, timeout: 120_000 },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'android', use: { ...devices['Pixel 7'] } },
    { name: 'iphone', use: { ...devices['iPhone 14'] } },
  ],
});

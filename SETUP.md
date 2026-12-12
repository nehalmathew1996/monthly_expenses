# Connect the private expense sheet

This app runs either on `localhost` or on GitHub Pages. Python serves only the dashboard files when running locally; the browser requests the configured Expense tracker sheet directly after you sign in. The app keeps the access token in memory and makes read requests only. It does not write sheet values or save them locally.

## Google Cloud setup

1. Create a Google Cloud project, or choose one you already own.
2. Enable **Google Sheets API** for that project.
3. In **Google Auth Platform**, configure the consent screen. For a personal account, use the external audience and add your Google account as a test user while the app is in testing mode. Add the `.../auth/spreadsheets.readonly` scope.
4. Create an OAuth client with application type **Web application**. Add these exact authorized JavaScript origins:
   - `http://localhost:8765`
   - `https://nehalmathew1996.github.io`

   This app uses the browser token flow; do not put a client secret in the app.
5. Copy the OAuth client ID into `google-config.js`.
6. In PowerShell, from this folder, run `py app.py`. Click **Connect Google Sheet**, sign in, and the app reads the configured Expense tracker dashboard without a file-selection dialog.

The OAuth scope is `spreadsheets.readonly`, which allows read-only access to Google Sheets. The app only sends read requests for the configured spreadsheet. `google-config.js` is included in the GitHub repository because the browser needs the OAuth client ID. The client ID is a browser-visible identifier, not a password.

Google may show a consent or testing notice for your own app. Check that the app name and Google Cloud project are yours before approving. You can revoke access later from your Google Account's third-party connections page.

## GitHub Pages

The repository includes a GitHub Actions workflow that deploys the static dashboard to GitHub Pages whenever `main` changes. After the repository is created, enable Pages in **Settings > Pages** and select **GitHub Actions** as the source.

The deployed dashboard is available at:

`https://nehalmathew1996.github.io/monthly_expenses/`

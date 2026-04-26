import "./globals.css";

export const metadata = { title: "Future Wars Contingency — RESEARCH-ONLY" };

const DISCLAIMER =
  "RESEARCH-ONLY: Research and contingency simulation using published-constraint-only data. " +
  "No operational outputs, no targeting assistance, no autonomous-weapons relevance.";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div
          role="alert"
          className="sticky top-0 z-50 w-full bg-red-700 text-white text-sm px-4 py-2 text-center font-semibold"
        >
          {DISCLAIMER}
        </div>
        {children}
        <footer className="w-full bg-red-50 border-t border-red-300 text-red-800 text-xs px-4 py-3 text-center">
          {DISCLAIMER}
        </footer>
      </body>
    </html>
  );
}

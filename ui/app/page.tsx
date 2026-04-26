"use client";

// RESEARCH-ONLY: Research and contingency simulation using published-constraint-only data.
// No operational outputs, no targeting assistance, no autonomous-weapons relevance.

import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API ?? "http://localhost:8000";

const COUNTRIES = [
  "USA","CHN","RUS","IND","GBR","FRA","DEU","JPN","KOR","BRA",
  "ZAF","NGA","EGY","TUR","IRN","SAU","ARE","ISR","AUS","CAN",
];

type TrajStep = {
  step: number;
  military_expenditure_usd_mn: number;
  public_statement_index: number;
  treaty_status_score: number;
};
type ScenarioResp = {
  trajectory: TrajStep[];
  trajectory_label: string;
  constraints_acknowledged: Record<string, unknown>;
  ethical_disclaimer: string;
};

export default function Home() {
  const [country, setCountry] = useState("USA");
  const [horizon, setHorizon] = useState(10);
  const [milexGrowth, setMilexGrowth] = useState(0.02);
  const [psiShift, setPsiShift] = useState(0.0);
  const [resp, setResp] = useState<ScenarioResp | null>(null);
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    const r = await fetch(`${API}/scenario`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        country, horizon_years: horizon,
        exo_milex_growth: milexGrowth, exo_psi_shift: psiShift, seed: 7,
      }),
    });
    setResp(await r.json());
    setLoading(false);
  }

  return (
    <main className="min-h-screen p-8 max-w-4xl mx-auto relative">
      <div className="absolute top-2 right-2 bg-red-100 border border-red-400 text-red-800 text-[10px] px-2 py-1 rounded">
        RESEARCH ONLY · NO OPERATIONAL USE
      </div>

      <h1 className="text-3xl font-bold">Future Wars Contingency — Research Simulator</h1>
      <p className="opacity-70 mb-2">
        Stylised trajectory simulation over published-constraint inputs (treaty status,
        public-statement index, alliance memberships, military-expenditure totals).
      </p>
      <p className="text-xs italic text-red-700 mb-6">
        Research-only. No operational outputs. No targeting. No autonomous-weapons relevance.
      </p>

      <section className="rounded-2xl border p-4 mb-4 grid grid-cols-2 md:grid-cols-4 gap-3">
        <label className="flex flex-col text-xs">
          country
          <select className="border rounded px-2 py-1 mt-1" value={country} onChange={(e) => setCountry(e.target.value)}>
            {COUNTRIES.map((c) => <option key={c}>{c}</option>)}
          </select>
        </label>
        <label className="flex flex-col text-xs">
          horizon (yrs)
          <input className="border rounded px-2 py-1 mt-1" type="number" min={1} max={30} value={horizon} onChange={(e) => setHorizon(Number(e.target.value))} />
        </label>
        <label className="flex flex-col text-xs">
          exo milex growth
          <input className="border rounded px-2 py-1 mt-1" type="number" step={0.01} value={milexGrowth} onChange={(e) => setMilexGrowth(Number(e.target.value))} />
        </label>
        <label className="flex flex-col text-xs">
          exo psi shift
          <input className="border rounded px-2 py-1 mt-1" type="number" step={0.01} value={psiShift} onChange={(e) => setPsiShift(Number(e.target.value))} />
        </label>
      </section>

      <button onClick={run} disabled={loading} className="rounded-xl px-4 py-2 bg-black text-white disabled:opacity-50">
        {loading ? "Simulating..." : "Run scenario"}
      </button>

      {resp && (
        <>
          <div className="mt-8 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60">Trajectory label</div>
            <div className="text-2xl font-semibold mt-1">{resp.trajectory_label}</div>
          </div>
          <div className="mt-4 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60 mb-2">Trajectory (per step)</div>
            <div className="overflow-x-auto">
              <table className="text-xs w-full">
                <thead><tr>
                  <th className="text-left">step</th><th>milex_usd_mn</th><th>psi</th><th>treaty_score</th>
                </tr></thead>
                <tbody>
                  {resp.trajectory.map((s) => (
                    <tr key={s.step} className="border-t">
                      <td>{s.step}</td>
                      <td className="text-right">{s.military_expenditure_usd_mn.toFixed(0)}</td>
                      <td className="text-right">{s.public_statement_index.toFixed(3)}</td>
                      <td className="text-right">{s.treaty_status_score.toFixed(3)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
          <div className="mt-4 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60 mb-1">Constraints acknowledged</div>
            <pre className="text-xs overflow-x-auto">{JSON.stringify(resp.constraints_acknowledged, null, 2)}</pre>
          </div>
          <div className="mt-4 rounded-xl border-2 border-red-500 bg-red-50 text-red-900 p-3 text-xs italic">
            {resp.ethical_disclaimer}
          </div>
        </>
      )}
    </main>
  );
}

import { useQuery } from '@tanstack/react-query';
import { Route, Routes } from 'react-router';

function Home() {
  const health = useQuery({
    queryKey: ['health'],
    queryFn: async () => {
      const res = await fetch('/api/health');
      if (!res.ok) throw new Error(`API returned ${res.status}`);
      return (await res.json()) as { ok: boolean };
    },
  });

  return (
    <main className="mx-auto max-w-2xl px-4 py-10">
      <h1 className="text-2xl font-semibold text-slate-900">OnboardCheck</h1>
      <p className="mt-2 text-slate-600">Merchant onboarding checks for Payvora (fictional).</p>
      <p className="mt-6 text-sm" role="status">
        API status:{' '}
        {health.isPending ? 'checking…' : health.isError ? 'unreachable' : 'online'}
      </p>
    </main>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
    </Routes>
  );
}

export default function Home() {
  return (
    <main className="min-h-screen bg-slate-100 p-8 text-black">
      <h1 className="text-4xl font-bold mb-8 text-slate-900">
        Stock Portfolio Analytics Dashboard
      </h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

        <div className="bg-white rounded-xl shadow p-6">
          <h2 className="text-lg font-semibold text-slate-700">
            Portfolio Value
          </h2>
          <p className="text-3xl font-bold mt-2">
            ₹108,000
          </p>
        </div>

        <div className="bg-white rounded-xl shadow p-6">
          <h2 className="text-lg font-semibold text-slate-700">
            Profit / Loss
          </h2>
          <p className="text-3xl font-bold text-green-600 mt-2">
            ₹15,000
          </p>
        </div>

        <div className="bg-white rounded-xl shadow p-6">
          <h2 className="text-lg font-semibold text-slate-700">
            Diversification Score
          </h2>
          <p className="text-3xl font-bold mt-2">
            50%
          </p>
        </div>

      </div>

      <div className="bg-white rounded-xl shadow p-6 mt-8">
        <h2 className="text-xl font-semibold mb-4">
          Holdings
        </h2>

        <table className="w-full">
          <thead>
            <tr className="border-b">
              <th className="text-left p-2 text-slate-700">Symbol</th>
              <th className="text-left p-2 text-slate-700">Quantity</th>
            </tr>
          </thead>

          <tbody>
            <tr>
              <td className="p-2">TCS</td>
              <td className="p-2">10</td>
            </tr>

            <tr>
              <td className="p-2">INFY</td>
              <td className="p-2">20</td>
            </tr>

            <tr>
              <td className="p-2">RELIANCE</td>
              <td className="p-2">5</td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  );
}
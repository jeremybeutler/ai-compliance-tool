type Props = {
  stats: {
    passed: number;
    failed: number;
    notReviewed: number;
  };
};

export default function ComplianceProgress({ stats }: Props) {
  return (
    <div className="col-span-12 bg-white rounded-xl shadow p-6">
      <h2 className="font-semibold">Overall Compliance Progress</h2>
      <ul className="flex justify-center gap-4 text-sm mt-2">
        <li>✅ Passed: {stats.passed}</li>
        {/* <li>🟡 Partial: {stats.partial}}</li> */}
        <li>❌ Failed: {stats.failed}</li>
        <li>❓ Not Reviewed: {stats.notReviewed}</li>
      </ul>
  </div>
  );
}

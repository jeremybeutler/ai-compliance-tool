export default function EvidenceList() {
  return (
    <div>
      <h2 className="font-semibold mb-2">Context & Evidence</h2>
      <ul className="text-sm space-y-1">
        <li>🟢 IAM Policy Document</li>
        <li>🟢 Authentication Logs</li>
        <li>🟢 MFA Enforcement Enabled</li>
        <li className="text-red-500">
          🔴 Device Authorization Policy (Missing)
        </li>
      </ul>
    </div>
  );
}

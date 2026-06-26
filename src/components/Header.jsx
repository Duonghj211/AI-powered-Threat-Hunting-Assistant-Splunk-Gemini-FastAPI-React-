import { Shield } from "lucide-react";

function Header() {
  return (
    <div className="text-center mb-10">

      <div className="flex justify-center mb-4">
        <Shield
          size={60}
          className="text-blue-600"
        />
      </div>

      <h1 className="text-4xl font-bold">
        Threat Hunting Query Generator
      </h1>

      <p className="text-gray-500 mt-2">
        Natural Language → KQL / SPL / Sigma
      </p>

    </div>
  );
}

export default Header;
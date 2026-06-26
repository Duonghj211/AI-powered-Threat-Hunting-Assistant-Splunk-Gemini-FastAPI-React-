import { Copy } from "lucide-react";

function ResultBox({
  result
}) {

  const copyText = () => {

    navigator.clipboard.writeText(
      result
    );
  };

  return (

    <div className="bg-white rounded-2xl shadow-lg p-6 mt-6">

      <div className="flex justify-between mb-4">

        <h2 className="text-xl font-semibold">
          Generated Query
        </h2>

        <button
          onClick={copyText}
          className="
            flex
            items-center
            gap-2
            bg-gray-100
            hover:bg-gray-200
            px-3
            py-2
            rounded-lg
          "
        >
          <Copy size={16} />
          Copy
        </button>

      </div>

      <pre
        className="
          bg-slate-900
          text-green-400
          p-4
          rounded-xl
          overflow-auto
          min-h-[250px]
        "
      >
        {
          result ||
          "Result will appear here..."
        }
      </pre>

    </div>
  );
}

export default ResultBox;
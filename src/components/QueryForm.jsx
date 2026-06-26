function QueryForm({
  question,
  setQuestion,
  platform,
  setPlatform,
  generateQuery,
  loading
}) {
  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-xl font-semibold mb-4">
        Enter Request
      </h2>

      <textarea
        value={question}
        onChange={(e) =>
          setQuestion(e.target.value)
        }
        placeholder="Ví dụ: Tìm tất cả máy chạy powershell.exe kết nối ra Internet trong 24 giờ qua"
        className="
          w-full
          h-40
          border
          rounded-xl
          p-4
          focus:outline-none
          focus:ring-2
          focus:ring-blue-500
        "
      />

      <div className="flex justify-between items-center mt-4">

        <select
          value={platform}
          onChange={(e) =>
            setPlatform(e.target.value)
          }
          className="
            border
            rounded-lg
            px-4
            py-2
          "
        >
          <option value="KQL">
            KQL
          </option>

          <option value="SPL">
            SPL
          </option>

          <option value="SIGMA">
            SIGMA
          </option>

        </select>

        <button
          onClick={generateQuery}
          className="
            bg-blue-600
            hover:bg-blue-700
            text-white
            px-6
            py-2
            rounded-lg
            transition
          "
        >
          {
            loading
              ? "Generating..."
              : "Generate"
          }
        </button>

      </div>

    </div>
  );
}

export default QueryForm;
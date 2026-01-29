interface BarChartProps {
  data: {
    label: string;
    value: number;
    color: string;
  }[];
  height?: number;
}

export function BarChart({ data, height = 160 }: BarChartProps) {
  const max = Math.max(1, ...data.map((d) => d.value));
  const barW = `${100 / data.length}%`;

  return (
    <div className="w-full" style={{ height }}>
      <div className="flex h-full items-end gap-4">
        {data.map((d) => {
          const h = Math.round((d.value / max) * (height - 40));
          return (
            <div key={d.label} className="flex-1" style={{ width: barW }}>
              <div
                className="mx-auto w-8 rounded-md transition-opacity"
                style={{ height: h, backgroundColor: d.color, opacity: d.value === 0 ? 0.3 : 1 }}
                aria-label={`${d.label}: ${d.value}`}
              />
              <div className="mt-2 text-center text-xs text-gray-600">
                {d.label}
                <div className="font-medium text-gray-900">{d.value}</div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

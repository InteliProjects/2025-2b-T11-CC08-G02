'use client'

import {
  Bar,
  BarChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import { useTopActivities } from '@/hooks'
import { Loader2 } from 'lucide-react'

export function ActivitiesChart() {
  const { data: activitiesData, isLoading } = useTopActivities(7);

  if (isLoading) {
    return (
      <div className="flex h-[350px] items-center justify-center">
        <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
      </div>
    );
  }

  return (
    <ResponsiveContainer width="100%" height={350}>
      <BarChart
        data={activitiesData || []}
        margin={{
          top: 5,
          right: 10,
          left: 10,
          bottom: 80,
        }}
      >
        <XAxis
          dataKey="name"
          stroke="#888888"
          fontSize={12}
          tickLine={false}
          axisLine={false}
          angle={-45}
          textAnchor="end"
          interval={0}
          dy={10}
        />
        <YAxis
          stroke="#888888"
          fontSize={12}
          tickLine={false}
          axisLine={false}
          tickFormatter={(value) => `${value}`}
        />
        <Tooltip
          wrapperStyle={{ zIndex: 50 }}
          // Opcional: Estiliza o tooltip para ficar mais bonito
          content={({ active, payload, label }) => {
            if (active && payload && payload.length) {
              return (
                <div className="rounded-lg border bg-background p-2 shadow-sm">
                  <div className="flex flex-col">
                    <span className="text-sm font-bold text-foreground">
                      {label}
                    </span>
                    <span className="text-xs text-muted-foreground">
                      Sessões: {payload[0].value}
                    </span>
                  </div>
                </div>
              )
            }
            return null
          }}
        />
        <Bar dataKey="executions" fill="#000000" radius={[4, 4, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  )
}
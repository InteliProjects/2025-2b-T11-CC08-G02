'use client';

import { ROUTES } from '@/constants';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { useEffect, useState, useRef } from 'react';
import { useSensorData, SensorReading } from '@/hooks';
import { LineChart } from '@/components/charts/LineChart';
import { useDeviceConnection } from '@/hooks/useDeviceConnection';
import { ArrowLeft, Activity, Battery, Wifi, AlertCircle } from 'lucide-react';

interface SensorData {
  id: string;
  name: string;
  position: string;
  value: number;
  maxValue: number;
  unit: string;
  history: number[];
}

const SENSORS: SensorData[] = [
  {
    id: 'thumb',
    name: 'Polegar',
    position: 'Polpa do dedo',
    value: 0,
    maxValue: 1023,
    unit: 'N',
    history: [],
  },
  {
    id: 'index',
    name: 'Indicador',
    position: 'Polpa do dedo',
    value: 0,
    maxValue: 1023,
    unit: 'N',
    history: [],
  },
  {
    id: 'middle',
    name: 'Médio',
    position: 'Polpa do dedo',
    value: 0,
    maxValue: 1023,
    unit: 'N',
    history: [],
  },
  {
    id: 'ring',
    name: 'Anelar',
    position: 'Polpa do dedo',
    value: 0,
    maxValue: 1023,
    unit: 'N',
    history: [],
  },
  {
    id: 'pinky',
    name: 'Mindinho',
    position: 'Polpa do dedo',
    value: 0,
    maxValue: 1023,
    unit: 'N',
    history: [],
  },
];

const SENSOR_MAP: Record<string, keyof SensorReading> = {
  thumb: 'thumb',
  index: 'index',
  middle: 'middle',
  ring: 'ring',
  pinky: 'pinky',
};

export default function DeviceDetailsPage() {
  const router = useRouter();
  const { isConnected, connectedDevice, gattServer } = useDeviceConnection();
    
  const { startNotifications } = useSensorData({ gattServer });
  const [sensors, setSensors] = useState<SensorData[]>(SENSORS);
  const [isMonitoring, setIsMonitoring] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const cleanupRef = useRef<(() => void) | null>(null);

  useEffect(() => {
    if (!isConnected) {
      router.push(ROUTES.HOME);
      return;
    }

    if (!isMonitoring || !gattServer) {
      return;
    }

    startNotifications((sensorReading) => {
      setSensors((prev) =>
        prev.map((sensor) => {
          const sensorKey = SENSOR_MAP[sensor.id];
          const newValue = sensorReading[sensorKey] || 0;
          const newHistory = [...sensor.history, newValue].slice(-20);

          return {
            ...sensor,
            value: newValue,
            history: newHistory,
          };
        })
      );
      setError(null);
    }).then((cleanup) => {
      cleanupRef.current = cleanup;
    }).catch((err) => {
      setError('Erro ao ler dados do dispositivo.');
    });

    return () => {
      if (cleanupRef.current) {
        cleanupRef.current();
        cleanupRef.current = null;
      }
    };
  }, [isConnected, isMonitoring, gattServer, router, startNotifications]);

  const getSensorColor = (value: number, maxValue: number) => {
    const percentage = (value / maxValue) * 100;
    if (percentage < 30) return 'bg-green-500';
    if (percentage < 60) return 'bg-yellow-500';
    if (percentage < 80) return 'bg-orange-500';
    return 'bg-red-500';
  };

  const totalForce = sensors.reduce((sum, sensor) => sum + sensor.value, 0);
  const averageForce = Math.round(totalForce / sensors.length);

  return (
    <div className="container mx-auto p-8">
      <div className="mb-6 flex items-center justify-between">
        <div className="flex items-center gap-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => router.back()}
            className="gap-2"
          >
            <ArrowLeft className="h-4 w-4" />
            Voltar
          </Button>
          <div>
            <h1 className="text-3xl font-semibold text-gray-900">
              Detalhes da Luva
            </h1>
            <p className="mt-1 text-sm text-gray-600">
              Monitoramento em tempo real dos sensores
            </p>
          </div>
        </div>
        <Button
          variant={isMonitoring ? 'default' : 'outline'}
          onClick={() => setIsMonitoring(!isMonitoring)}
          className="gap-2"
        >
          <Activity className="h-4 w-4" />
          {isMonitoring ? 'Pausar Monitoramento' : 'Retomar Monitoramento'}
        </Button>
      </div>

      {isMonitoring && !error && (
        <div className="mb-4 rounded-lg border border-green-200 bg-green-50 p-4">
          <div className="flex items-center gap-3">
            <div className="flex h-2 w-2 rounded-full bg-green-600 animate-pulse" />
            <p className="text-sm font-medium text-green-900">
              Recebendo dados em tempo real do dispositivo
            </p>
          </div>
        </div>
      )}

      {error && (
        <div className="mb-4 rounded-lg border border-red-200 bg-red-50 p-4">
          <div className="flex items-start gap-3">
            <AlertCircle className="h-5 w-5 text-red-600 shrink-0 mt-0.5" />
            <div>
              <h4 className="text-sm font-semibold text-red-900 mb-1">
                Erro de Conexão
              </h4>
              <p className="text-sm text-red-700">{error}</p>
            </div>
          </div>
        </div>
      )}

      {connectedDevice && (
        <div className="mb-6 grid grid-cols-1 gap-4 md:grid-cols-3">
          <div className="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Dispositivo</p>
                <p className="mt-1 text-lg font-semibold text-gray-900">
                  {connectedDevice.name}
                </p>
              </div>
              <Wifi className="h-8 w-8 text-green-600" />
            </div>
          </div>
          <div className="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Força Total</p>
                <p className="mt-1 text-lg font-semibold text-gray-900">
                  {totalForce} N
                </p>
              </div>
              <Activity className="h-8 w-8 text-blue-600" />
            </div>
          </div>
          <div className="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Força Média</p>
                <p className="mt-1 text-lg font-semibold text-gray-900">
                  {averageForce} N
                </p>
              </div>
              <Battery className="h-8 w-8 text-purple-600" />
            </div>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        {sensors.map((sensor, index) => {
          const percentage = (sensor.value / sensor.maxValue) * 100;
          const chartColors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899'];
          const chartColor = chartColors[index % chartColors.length];

          return (
            <div
              key={sensor.id}
              className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm overflow-hidden"
            >
              <div className="mb-4 flex items-center justify-between">
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">
                    {sensor.name}
                  </h3>
                  <p className="mt-1 text-sm text-gray-600">{sensor.position}</p>
                </div>
                <div className="text-right">
                  <p className="text-2xl font-bold text-gray-900">
                    {sensor.value}
                  </p>
                  <p className="text-xs text-gray-500">{sensor.unit}</p>
                </div>
              </div>

              <div className="mb-4">
                <div className="mb-2 flex items-center justify-between text-xs text-gray-600">
                  <span>Intensidade</span>
                  <span>{Math.round(percentage)}%</span>
                </div>
                <div className="h-3 w-full overflow-hidden rounded-full bg-gray-200">
                  <div
                    className={`h-full transition-all duration-300 ${getSensorColor(
                      sensor.value,
                      sensor.maxValue
                    )}`}
                    style={{ width: `${percentage}%` }}
                  />
                </div>
              </div>

              {sensor.history.length > 0 && (
                <div className="mt-4 w-full">
                  <p className="mb-2 text-xs font-medium text-gray-700">
                    Histórico (últimos 10s)
                  </p>
                  <div className="h-48 w-full">
                    <LineChart
                      data={sensor.history.map((value, idx) => ({
                        time: `${(idx * 0.5).toFixed(1)}s`,
                        value,
                      }))}
                      color={chartColor}
                      height={192}
                    />
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>

      {!isMonitoring && (
        <div className="mt-6 rounded-lg border border-yellow-200 bg-yellow-50 p-4 text-center">
          <p className="text-sm text-yellow-800">
            Monitoramento pausado. Clique em "Retomar Monitoramento" para continuar.
          </p>
        </div>
      )}
    </div>
  );
}


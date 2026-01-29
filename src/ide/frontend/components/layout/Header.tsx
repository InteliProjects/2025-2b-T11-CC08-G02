"use client";

import Link from "next/link";
import { ROUTES } from "@/constants";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Palette } from "lucide-react";
import { useColorblindMode } from "@/hooks/useColorblindMode";
import { useDeviceConnection } from "@/hooks/useDeviceConnection";
import {
  Bluetooth,
  BluetoothConnected,
  AlertCircle,
  Info,
  LogOut,
  ChevronDown,
} from "lucide-react";

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";

function ColorblindToggle() {
  const { isColorblind, toggle } = useColorblindMode();

  return (
    <Button
      onClick={toggle}
      variant={isColorblind ? "secondary" : "outline"}
      size="sm"
      aria-pressed={isColorblind}
      title="Alternar modo daltônico"
      className={isColorblind ? "ring-2 ring-primary/30" : ""}
    >
      <Palette className="h-4 w-4" />
      <span className="hidden sm:inline">Daltonismo</span>
    </Button>
  );
}

function BrandLogo() {
  return (
    <div className="flex items-center gap-3">
      <div className="flex h-10 w-10 items-center justify-center rounded-xl border border-white/20 bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-lg shadow-purple-500/30 transition-transform duration-300 group-hover:scale-105">
        <span className="text-base font-black tracking-tight">R</span>
      </div>
      <div className="flex flex-col leading-tight">
        <span className="text-lg font-semibold tracking-tight text-gray-900">
          RehabSense
        </span>
        <span className="text-[11px] uppercase tracking-[0.45em] text-gray-400">
          IDE
        </span>
      </div>
    </div>
  );
}

export function Header() {
  const router = useRouter();
  const {
    isConnecting,
    isConnected,
    connectedDevice,
    error,
    connect,
    disconnect,
    checkBluetoothSupport,
  } = useDeviceConnection();

  const [bluetoothSupported, setBluetoothSupported] = useState(false);
  const [isMounted, setIsMounted] = useState(false);

  useEffect(() => {
    setIsMounted(true);
    setBluetoothSupported(checkBluetoothSupport());
  }, [checkBluetoothSupport]);

  const handleViewDetails = () => {
    router.push(ROUTES.DEVICE_DETAILS);
  };

  return (
    <header className="border-b border-gray-200 bg-gradient-to-r from-white via-white to-gray-50">
      <div className="flex h-16 items-center justify-between px-6">
        <Link
          href={ROUTES.HOME}
          className="group inline-flex"
          aria-label="Voltar para a página inicial"
        >
          <BrandLogo />
        </Link>

        {/* Botões de ação (modo daltônico, conexão Bluetooth, etc.) */}
        <div className="flex items-center gap-3">
          {/* Colorblind mode toggle */}
          {isMounted && <ColorblindToggle />}
          {isMounted && !bluetoothSupported && (
            <div className="flex items-center gap-2 text-xs text-yellow-600">
              <AlertCircle className="h-4 w-4" />
              <span className="hidden sm:inline">Bluetooth não suportado</span>
            </div>
          )}

          {isConnected && connectedDevice ? (
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <Button
                  variant="outline"
                  size="sm"
                  className="gap-2"
                  disabled={isConnecting}
                >
                  <BluetoothConnected className="h-4 w-4 text-green-600" />
                  <span className="hidden sm:inline">
                    {connectedDevice.name.length > 15
                      ? `${connectedDevice.name.substring(0, 15)}...`
                      : connectedDevice.name}
                  </span>
                  <span className="sm:hidden">Conectado</span>
                  <ChevronDown className="h-3 w-3 ml-1" />
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-48">
                <DropdownMenuItem onClick={handleViewDetails} className="gap-2">
                  <Info className="h-4 w-4" />
                  Ver Detalhes
                </DropdownMenuItem>
                <DropdownMenuSeparator />
                <DropdownMenuItem
                  onClick={disconnect}
                  variant="destructive"
                  className="gap-2"
                >
                  <LogOut className="h-4 w-4" />
                  Desconectar
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          ) : (
            <Button
              onClick={connect}
              variant="default"
              size="sm"
              className="gap-2"
              disabled={isConnecting || !bluetoothSupported}
            >
              {isConnecting ? (
                <>
                  <Bluetooth className="h-4 w-4 animate-pulse" />
                  <span className="hidden sm:inline">Conectando...</span>
                  <span className="sm:hidden">...</span>
                </>
              ) : (
                <>
                  <Bluetooth className="h-4 w-4" />
                  <span className="hidden sm:inline">Conectar Luva</span>
                  <span className="sm:hidden">Conectar</span>
                </>
              )}
            </Button>
          )}

          {error && (
            <div className="hidden md:flex items-center gap-2 text-xs text-red-600 max-w-xs">
              <AlertCircle className="h-4 w-4 shrink-0" />
              <span className="truncate">{error}</span>
            </div>
          )}
        </div>
      </div>
    </header>
  );
}

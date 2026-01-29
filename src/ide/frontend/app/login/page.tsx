'use client';

import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { ROUTES } from '@/constants';
import { LogIn } from 'lucide-react';
import { useLoginForm } from '@/hooks/useLoginForm';

export default function LoginPage() {
  const { form, error, onSubmit } = useLoginForm();

  return (
    <div className="grid min-h-screen grid-cols-1 lg:grid-cols-2">
      {/* Coluna do formulário */}
      <div className="flex items-center justify-center p-8 lg:p-12 bg-gray-50">
        <div className="w-full max-w-md">
          <div className="mb-6">
            <h1 className="text-3xl font-semibold text-gray-900">Entrar</h1>
            <p className="mt-2 text-sm text-gray-600">Acesse sua conta para continuar</p>
          </div>

          <div className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm">
            <Form {...form}>
              <form onSubmit={onSubmit} className="space-y-6">
                <FormField
                  control={form.control}
                  name="username"
                  render={({ field, fieldState }) => (
                    <FormItem>
                      <FormLabel>Usuário</FormLabel>
                      <FormControl>
                        <input
                          type="text"
                          placeholder="seu_usuario"
                          className={`mt-2 w-full rounded-lg border px-4 py-2.5 text-sm text-gray-900 placeholder:text-gray-400 focus:outline-none focus:ring-1 ${
                            fieldState.error
                              ? 'border-red-300 focus:border-red-500 focus:ring-red-500'
                              : 'border-gray-300 focus:border-gray-900 focus:ring-gray-900'
                          }`}
                          {...field}
                        />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />

                <FormField
                  control={form.control}
                  name="password"
                  render={({ field, fieldState }) => (
                    <FormItem>
                      <FormLabel>Senha</FormLabel>
                      <FormControl>
                        <input
                          type="password"
                          placeholder="••••••••"
                          className={`mt-2 w-full rounded-lg border px-4 py-2.5 text-sm text-gray-900 placeholder:text-gray-400 focus:outline-none focus:ring-1 ${
                            fieldState.error
                              ? 'border-red-300 focus:border-red-500 focus:ring-red-500'
                              : 'border-gray-300 focus:border-gray-900 focus:ring-gray-900'
                          }`}
                          {...field}
                        />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />

                {error && (
                  <div className="rounded-md bg-red-50 p-3 text-sm text-red-700">
                    {error}
                  </div>
                )}

                <Button type="submit" className="w-full" disabled={form.formState.isSubmitting}>
                  <LogIn className="mr-2 h-4 w-4" />
                  {form.formState.isSubmitting ? 'Entrando...' : 'Entrar'}
                </Button>
              </form>
            </Form>
          </div>

          <div className="mt-4 text-center text-sm text-gray-600">
            Não tem uma conta?{' '}
            <Link href={ROUTES.REGISTER} className="text-gray-900 underline">
              Cadastre-se
            </Link>
          </div>
        </div>
      </div>

      {/* Coluna visual com bloco preto texturizado e marca */}
      <div
        className="relative hidden overflow-hidden bg-gray-950 lg:block"
        style={{
          backgroundImage:
            'radial-gradient(rgba(255,255,255,0.06) 1px, transparent 1px), radial-gradient(rgba(255,255,255,0.04) 1px, transparent 1px)',
          backgroundSize: '24px 24px, 48px 48px',
          backgroundPosition: '0 0, 12px 12px',
        }}
      >
        <div className="absolute inset-0 bg-linear-to-br from-gray-950 via-gray-900/80 to-black/80" />
        <div className="relative z-10 flex h-full items-center justify-center p-12">
          <div className="text-center">
            <div className="mx-auto mb-6 flex h-16 w-16 items-center justify-center rounded-xl bg-white/10">
              <span className="text-xl font-bold text-white">R</span>
            </div>
            <h2 className="text-5xl font-extrabold tracking-tight text-white md:text-6xl">
              RehabSense
            </h2>
            <p className="mt-3 max-w-md text-balance text-sm text-gray-300">
              IDE Programável para Avaliação e Treino de Padrões de Preensão Manual
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
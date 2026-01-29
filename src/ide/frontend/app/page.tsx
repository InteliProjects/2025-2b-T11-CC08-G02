'use client';

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from "@/components/ui/dropdown-menu"
import { Button } from "@/components/ui/button"
import { Users, FileCode, Play, Target, MoreHorizontal, Loader2 } from "lucide-react"
import { SessionsChart } from "@/components/charts/SessionsChart"
import { ActivitiesChart } from "@/components/charts/ActivitiesChart"
import { useDashboardStats, useRecentResults } from "@/hooks"

export default function Home() {
  const { data: stats, isLoading: statsLoading } = useDashboardStats();
  const { data: recentResults, isLoading: resultsLoading } = useRecentResults(5);

  const isLoading = statsLoading || resultsLoading;

  if (isLoading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    );
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-linear-to-br from-blue-50 to-indigo-100">
      <main className="flex flex-1 flex-col gap-4 p-4 lg:gap-6 lg:p-6 ">
        {/* Statistics Cards */}
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Pacientes Registrados</CardTitle>
              <Users className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.totalPatients || 0}</div>
              <p className="text-xs text-muted-foreground">Total de pacientes no sistema</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Atividades Criadas</CardTitle>
              <FileCode className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.totalActivities || 0}</div>
              <p className="text-xs text-muted-foreground">Programas de reabilitação disponíveis</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Sessões Realizadas</CardTitle>
              <Play className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{(stats?.totalSessions || 0).toLocaleString()}</div>
              <p className="text-xs text-muted-foreground">Atividades executadas</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Taxa Média de Sucesso</CardTitle>
              <Target className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.averageSuccessRate || 0}%</div>
              <p className="text-xs text-muted-foreground">Score médio de todas as sessões</p>
            </CardContent>
          </Card>
        </div>

        {/* Charts Section */}
        <div className="grid gap-4 md:grid-cols-2">
          <Card>
            <CardHeader>
              <CardTitle>Sessões ao Longo do Tempo</CardTitle>
              <CardDescription>Número de atividades realizadas nos últimos 30 dias.</CardDescription>
            </CardHeader>
            <CardContent>
              <SessionsChart />
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Atividades Mais Utilizadas</CardTitle>
              <CardDescription>Contagem de execuções por atividade.</CardDescription>
            </CardHeader>
            <CardContent>
              <ActivitiesChart />
            </CardContent>
          </Card>
        </div>

        {/* Recent Results Table */}
        <Card>
          <CardHeader>
            <CardTitle>Resultados Recentes</CardTitle>
            <CardDescription>Lista das últimas sessões de reabilitação concluídas.</CardDescription>
          </CardHeader>
          <CardContent>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>ID Sessão</TableHead>
                  <TableHead>Paciente</TableHead>
                  <TableHead>Atividade</TableHead>
                  <TableHead>Data</TableHead>
                  <TableHead>Resultado/Score</TableHead>
                  <TableHead className="text-right">Ações</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {recentResults && recentResults.length > 0 ? (
                  recentResults.map((result) => (
                    <TableRow key={result.id}>
                      <TableCell className="font-medium">{result.id}</TableCell>
                      <TableCell>{result.patient}</TableCell>
                      <TableCell>{result.activity}</TableCell>
                      <TableCell>{new Date(result.date).toLocaleDateString("pt-BR")}</TableCell>
                      <TableCell>
                        <span
                          className={`font-medium ${result.score >= 85 ? "text-green-600" : result.score >= 70 ? "text-yellow-600" : "text-red-600"}`}
                        >
                          {result.score}%
                        </span>
                      </TableCell>
                      <TableCell className="text-right">
                        <DropdownMenu>
                          <DropdownMenuTrigger asChild>
                            <Button variant="ghost" className="h-8 w-8 p-0">
                              <span className="sr-only">Abrir menu</span>
                              <MoreHorizontal className="h-4 w-4" />
                            </Button>
                          </DropdownMenuTrigger>
                          <DropdownMenuContent align="end">
                            <DropdownMenuItem>Ver Detalhes</DropdownMenuItem>
                            <DropdownMenuItem>Exportar Dados</DropdownMenuItem>
                            <DropdownMenuItem>Comparar Resultados</DropdownMenuItem>
                          </DropdownMenuContent>
                        </DropdownMenu>
                      </TableCell>
                    </TableRow>
                  ))
                ) : (
                  <TableRow>
                    <TableCell colSpan={6} className="text-center text-muted-foreground">
                      Nenhum resultado disponível
                    </TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}

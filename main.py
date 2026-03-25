def main():
    import psutil
    import time
    import datetime
    from rich.console import Console
    from rich.layout import Layout
    from rich.panel import Panel
    from rich.live import Live
    from rich.table import Table
    from rich.progress_bar import ProgressBar
    from rich.align import Align

    console = Console()

    # 🎨 Color logic
    def get_color(value):
        if value < 50:
            return "green"
        elif value < 80:
            return "yellow"
        return "red"

    # 📊 CPU Panel
    def cpu_panel():
        cpu_percent = psutil.cpu_percent()
        cores = psutil.cpu_percent(percpu=True)

        table = Table.grid(expand=True)
        table.add_row(f"[bold]CPU Usage:[/bold] {cpu_percent}%")

        for i, core in enumerate(cores):
            color = get_color(core)
            bar = ProgressBar(total=100, completed=core, width=20)
            table.add_row(f"Core {i+1}", f"[{color}]{bar}[/{color}] {core}%")

        return Panel(table, title="🧠 CPU", border_style="cyan")

    # 🧠 Memory Panel
    def memory_panel():
        mem = psutil.virtual_memory()
        color = get_color(mem.percent)

        bar = ProgressBar(total=100, completed=mem.percent, width=30)

        content = f"[{color}]{bar}[/{color}] {mem.percent}%"

        return Panel(content, title="💾 RAM", border_style="magenta")

    # 💽 Disk Panel
    def disk_panel():
        disk = psutil.disk_usage('/')
        color = get_color(disk.percent)

        bar = ProgressBar(total=100, completed=disk.percent, width=30)

        content = f"[{color}]{bar}[/{color}] {disk.percent}%"

        return Panel(content, title="💽 Disk", border_style="green")

    # 🌐 Network Panel
    def network_panel():
        net = psutil.net_io_counters()

        sent = round(net.bytes_sent / (1024**2), 2)
        recv = round(net.bytes_recv / (1024**2), 2)

        table = Table.grid()
        table.add_row("⬆ Sent:", f"{sent} MB")
        table.add_row("⬇ Received:", f"{recv} MB")

        return Panel(table, title="🌐 Network", border_style="yellow")

    # ⏱️ Uptime Panel
    def uptime_panel():
        boot = datetime.datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.datetime.now() - boot

        return Panel(
            Align.center(f"{str(uptime).split('.')[0]}"),
            title="⏱️ Uptime",
            border_style="white"
        )

    # 🧩 Layout
    def make_layout():
        layout = Layout()

        layout.split_column(
            Layout(name="top", size=3),
            Layout(name="main"),
            Layout(name="bottom", size=7)
        )

        layout["top"].update(
            Panel("[bold green]⚡ SYSTEM MONITOR DASHBOARD ⚡[/bold green]", style="bold")
        )

        layout["main"].split_row(
            Layout(cpu_panel()),
            Layout(memory_panel()),
            Layout(disk_panel())
        )

        layout["bottom"].split_row(
            Layout(network_panel()),
            Layout(uptime_panel())
        )

        return layout

    # 🔄 Live loop
    with Live(make_layout(), refresh_per_second=2, screen=True):
        while True:
            time.sleep(1)
            console.clear()
            console.print(make_layout())
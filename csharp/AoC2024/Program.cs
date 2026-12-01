using System.Diagnostics;

namespace AoC2024;

internal static class Program
{
    private const int Year = 2024;

    private static int Main(string[] args)
    {
        if (args.Length != 1 || !int.TryParse(args[0], out var day))
        {
            Console.Error.WriteLine("Usage: AoC2024 <day>");
            return 2;
        }

        var type = Type.GetType($"AoC2024.Day{day:D2}");
        if (type is null)
        {
            Console.Error.WriteLine($"No solution for {Year} day {day}");
            return 1;
        }

        var data = File.ReadAllText(InputPath(day));
        Console.WriteLine($"{Year} day {day}");
        foreach (var name in new[] { "Part1", "Part2" })
        {
            if (type.GetMethod(name) is not { } method) continue;
            var watch = Stopwatch.StartNew();
            var result = method.Invoke(null, [data]);
            Console.WriteLine($"  {name}  {result,-24} {watch.Elapsed.TotalSeconds,8:F3}s");
        }
        return 0;
    }

    private static string InputPath(int day)
    {
        for (var dir = new DirectoryInfo(AppContext.BaseDirectory); dir is not null; dir = dir.Parent)
        {
            var path = Path.Combine(dir.FullName, "inputs", Year.ToString(), $"day{day:D2}.txt");
            if (File.Exists(path)) return path;
        }
        throw new FileNotFoundException($"No inputs/{Year}/day{day:D2}.txt above {AppContext.BaseDirectory}; fetch it with: uv run aoc.py new {Year} {day}");
    }
}

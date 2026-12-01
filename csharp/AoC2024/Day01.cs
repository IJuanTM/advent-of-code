namespace AoC2024;

public static class Day01
{
    public static object Part1(string data)
    {
        var pairs = data.Split('\n', StringSplitOptions.RemoveEmptyEntries)
            .Select(line => line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray())
            .ToArray();
        var left = pairs.Select(p => p[0]).Order();
        var right = pairs.Select(p => p[1]).Order();
        return left.Zip(right, (l, r) => Math.Abs(l - r)).Sum();
    }
}

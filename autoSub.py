import argparse
import os
from modules import depsCheck
from modules import autoSubGenSubs, autoSubEmbedSubs, autoSubEmbedSubsMulti

def main():
    depsCheck.check_dependencies()

    parser = argparse.ArgumentParser(description="AutoSub CLI")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--mode", required=True, choices=["eng_srt", "eng_embed", "multi_embed"])
    parser.add_argument("--lang", help="Target language for multi_embed")
    parser.add_argument("--output", help="Output file name (video or subtitles)")
    parser.add_argument("--outdir", help="Optional output directory path")
    parser.add_argument("--single_sub", action="store_true",
                        help="Embed only target language subtitles (default: embed both original + target)")
    args = parser.parse_args()

    base = os.path.splitext(os.path.basename(args.input))[0]

    # If user gave an outdir, prepend it to whatever filename we build
    def make_path(filename):
        if args.outdir:
            return os.path.join(args.outdir, filename)
        return filename

    if args.mode == "eng_srt":
        args.output = args.output or make_path(f"{base}.srt")
        autoSubGenSubs.generate_subtitles(args.input, args.output)
        print(f"✅ Subtitles saved to {args.output}")

    elif args.mode == "eng_embed":
        args.output = args.output or make_path(f"{base}_eng.mkv")
        autoSubEmbedSubs.embed_english(args.input, args.output)
        print(f"✅ Video with English subs saved to {args.output}")

    elif args.mode == "multi_embed":
        if not args.lang:
            raise ValueError("Please provide --lang for multi_embed mode")
        args.output = args.output or make_path(f"{base}_{args.lang}.mkv")
        autoSubEmbedSubsMulti.embed_multilang(args.input, args.output, args.lang, args.single_sub, args.outdir)
        if args.single_sub:
            print(f"✅ Video with only {args.lang} subs saved to {args.output}")
        else:
            print(f"✅ Video with original + {args.lang} subs saved to {args.output}")

if __name__ == "__main__":
    main()